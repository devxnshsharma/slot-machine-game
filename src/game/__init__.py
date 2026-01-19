"""Game engine module.

Core slot machine game logic and state management.
"""

import random
from typing import List, Tuple
from dataclasses import dataclass
from src.config.settings import GameConfig
from src.utils.logger import get_logger
from src.utils.validators import InputValidator
from src.utils.exceptions import (
    ValidationError,
    InsufficientFundsError,
    InvalidBetError,
    GameStateError,
)


logger = get_logger(__name__)


@dataclass
class SpinResult:
    """Result of a single spin."""
    symbols: List[str]
    is_winner: bool
    winnings: int
    multiplier: float


class GameEngine:
    """Core game logic engine for slot machine."""
    
    def __init__(self, config: GameConfig):
        """Initialize game engine.
        
        Args:
            config: GameConfig instance.
        """
        self.config = config
        self.balance = config.INITIAL_BALANCE
        self.total_spins = 0
        self.total_winnings = 0
        self.total_losses = 0
        
        logger.info(
            f"Game engine initialized. "
            f"Starting balance: {self.balance}, "
            f"Symbols: {self.config.SYMBOLS}"
        )
    
    def validate_bet(self, bet: int) -> int:
        """Validate bet amount with security checks.
        
        Args:
            bet: Bet amount to validate.
            
        Returns:
            Validated bet amount.
            
        Raises:
            ValidationError: If bet format is invalid.
            InsufficientFundsError: If player doesn't have enough balance.
            InvalidBetError: If bet is outside allowed range.
        """
        # Validate format
        bet_int = InputValidator.validate_bet(
            bet,
            self.config.MIN_BET,
            self.config.MAX_BET,
        )
        
        # Check funds
        if bet_int > self.balance:
            raise InsufficientFundsError(self.balance, bet_int)
        
        logger.debug(f"Bet validated: {bet_int}")
        return bet_int
    
    def spin(self, bet: int) -> SpinResult:
        """Execute a single spin.
        
        Args:
            bet: Bet amount.
            
        Returns:
            SpinResult with outcome.
            
        Raises:
            ValidationError: If bet is invalid.
            InsufficientFundsError: If insufficient balance.
        """
        # Validate bet
        bet_int = self.validate_bet(bet)
        
        # Deduct bet from balance
        self.balance -= bet_int
        self.total_spins += 1
        
        # Generate spin result
        symbols = self._spin_logic()
        is_winner = symbols[0] == symbols[1] == symbols[2]
        
        # Calculate winnings
        winnings = 0
        multiplier = 1.0
        
        if is_winner:
            multiplier = self.config.get_payout_multiplier(symbols[0])
            winnings = int(bet_int * multiplier)
            self.balance += winnings
            self.total_winnings += winnings
        else:
            self.total_losses += bet_int
        
        result = SpinResult(
            symbols=symbols,
            is_winner=is_winner,
            winnings=winnings,
            multiplier=multiplier,
        )
        
        logger.info(
            f"Spin #{self.total_spins}: "
            f"symbols={symbols}, "
            f"winner={is_winner}, "
            f"winnings={winnings}, "
            f"balance={self.balance}"
        )
        
        return result
    
    def _spin_logic(self) -> List[str]:
        """Generate random spin result.
        
        Returns:
            List of 3 random symbols.
        """
        return [random.choice(self.config.SYMBOLS) for _ in range(3)]
    
    def get_balance(self) -> int:
        """Get current balance.
        
        Returns:
            Current balance.
        """
        return self.balance
    
    def set_balance(self, balance: int) -> None:
        """Set balance (for loading game state).
        
        Args:
            balance: New balance amount.
            
        Raises:
            ValidationError: If balance is invalid.
        """
        validated = InputValidator.validate_balance(balance)
        self.balance = validated
        logger.info(f"Balance set to: {self.balance}")
    
    def get_stats(self) -> dict:
        """Get game statistics.
        
        Returns:
            Dictionary with game stats.
        """
        return {
            "balance": self.balance,
            "total_spins": self.total_spins,
            "total_winnings": self.total_winnings,
            "total_losses": self.total_losses,
            "net_winnings": self.total_winnings - self.total_losses,
            "win_rate": (
                (self.total_winnings / (self.total_winnings + self.total_losses) * 100)
                if (self.total_winnings + self.total_losses) > 0
                else 0
            ),
        }
    
    def is_game_over(self) -> bool:
        """Check if game is over (no balance).
        
        Returns:
            True if balance is 0, False otherwise.
        """
        return self.balance <= 0
    
    def reset(self) -> None:
        """Reset game state."""
        self.balance = self.config.INITIAL_BALANCE
        self.total_spins = 0
        self.total_winnings = 0
        self.total_losses = 0
        logger.info("Game reset to initial state")

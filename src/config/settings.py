"""Configuration settings for the game.

This module provides centralized configuration management with environment-based settings.
"""

import os
import logging
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, List
from enum import Enum


class GameEnvironment(Enum):
    """Supported game environments."""
    DEVELOPMENT = "development"
    TESTING = "testing"
    PRODUCTION = "production"


@dataclass
class GameConfig:
    """Game configuration settings."""
    
    # Game mechanics
    INITIAL_BALANCE: int = 100
    MIN_BET: int = 1
    MAX_BET: int = 1000
    MIN_BET_AMOUNT: int = 1
    
    # Symbols and payouts
    SYMBOLS: List[str] = None
    PAYOUTS: Dict[str, float] = None
    
    # Animation settings
    SPIN_ITERATIONS: int = 15
    SPIN_DELAY_MS: int = 100
    
    # UI settings
    WINDOW_WIDTH: int = 600
    WINDOW_HEIGHT: int = 600
    PRIMARY_COLOR: str = "#2c3e50"
    ACCENT_COLOR: str = "#e74c3c"
    SUCCESS_COLOR: str = "#2ecc71"
    ERROR_COLOR: str = "#e74c3c"
    WARNING_COLOR: str = "#f1c40f"
    
    # Audio settings
    ENABLE_AUDIO: bool = True
    AUDIO_VOLUME: float = 0.8
    
    # Persistence
    SAVE_GAME_STATE: bool = True
    DATA_DIR: Path = None
    
    # Security
    MAX_LOGIN_ATTEMPTS: int = 5
    SESSION_TIMEOUT_MINUTES: int = 30
    ENABLE_INPUT_VALIDATION: bool = True
    MAX_BET_INCREASE_PERCENTAGE: int = 10
    
    # Development
    DEBUG_MODE: bool = False
    ENVIRONMENT: GameEnvironment = GameEnvironment.PRODUCTION
    
    def __post_init__(self):
        """Initialize default values."""
        if self.SYMBOLS is None:
            self.SYMBOLS = ['🍒', '🍉', '🍋', '🔔', '⭐']
        
        if self.PAYOUTS is None:
            self.PAYOUTS = {
                '🍒': 2.0,
                '🍉': 4.0,
                '🍋': 6.0,
                '🔔': 8.0,
                '⭐': 20.0,
            }
        
        if self.DATA_DIR is None:
            self.DATA_DIR = Path(__file__).parent.parent.parent / "data"
    
    def get_payout_multiplier(self, symbol: str) -> float:
        """Get payout multiplier for a symbol.
        
        Args:
            symbol: The symbol to get payout for.
            
        Returns:
            The payout multiplier (e.g., 2.0 for 2x).
            
        Raises:
            ValueError: If symbol is not in payouts.
        """
        if symbol not in self.PAYOUTS:
            raise ValueError(f"Unknown symbol: {symbol}")
        return self.PAYOUTS[symbol]
    
    @classmethod
    def from_environment(cls) -> "GameConfig":
        """Create config from environment variables.
        
        Returns:
            GameConfig instance with environment-based settings.
        """
        env = os.getenv("GAME_ENVIRONMENT", "production").lower()
        debug = os.getenv("DEBUG_MODE", "false").lower() == "true"
        
        config = cls(
            DEBUG_MODE=debug,
            ENVIRONMENT=GameEnvironment(env) if env in ["development", "testing", "production"] else GameEnvironment.PRODUCTION,
            ENABLE_AUDIO=os.getenv("ENABLE_AUDIO", "true").lower() == "true",
        )
        
        return config


@dataclass
class LogConfig:
    """Logging configuration settings."""
    
    LOG_LEVEL: int = logging.INFO
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    DATE_FORMAT: str = "%Y-%m-%d %H:%M:%S"
    LOG_DIR: Path = None
    LOG_FILE: str = "slot_machine.log"
    MAX_LOG_SIZE: int = 10 * 1024 * 1024  # 10MB
    BACKUP_COUNT: int = 5
    CONSOLE_OUTPUT: bool = True
    FILE_OUTPUT: bool = True
    
    def __post_init__(self):
        """Initialize default values."""
        if self.LOG_DIR is None:
            self.LOG_DIR = Path(__file__).parent.parent.parent / "logs"
        
        # Ensure log directory exists
        self.LOG_DIR.mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def from_environment(cls) -> "LogConfig":
        """Create config from environment variables.
        
        Returns:
            LogConfig instance with environment-based settings.
        """
        level_name = os.getenv("LOG_LEVEL", "INFO").upper()
        level = getattr(logging, level_name, logging.INFO)
        
        return cls(LOG_LEVEL=level)


def get_game_config() -> GameConfig:
    """Get the global game configuration instance.
    
    Returns:
        GameConfig instance.
    """
    return GameConfig.from_environment()


def get_log_config() -> LogConfig:
    """Get the global logging configuration instance.
    
    Returns:
        LogConfig instance.
    """
    return LogConfig.from_environment()

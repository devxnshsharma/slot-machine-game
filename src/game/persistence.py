"""Data persistence layer for game state."""

import json
import logging
from pathlib import Path
from typing import Optional, Dict, Any
from dataclasses import asdict
from src.game import GameEngine
from src.utils.logger import get_logger
from src.utils.validators import InputValidator
from src.utils.exceptions import GameException, ValidationError


logger = get_logger(__name__)


class GameStatePersistence:
    """Handles saving and loading game state."""
    
    def __init__(self, data_dir: Path):
        """Initialize persistence layer.
        
        Args:
            data_dir: Directory for storing game state.
        """
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.save_file = self.data_dir / "game_state.json"
        self.stats_file = self.data_dir / "stats.json"
        
        logger.info(f"Game state persistence initialized at {self.data_dir}")
    
    def save_game(self, engine: GameEngine) -> bool:
        """Save game state to disk.
        
        Args:
            engine: GameEngine instance to save.
            
        Returns:
            True if successful, False otherwise.
        """
        try:
            state = {
                "balance": engine.balance,
                "total_spins": engine.total_spins,
                "total_winnings": engine.total_winnings,
                "total_losses": engine.total_losses,
            }
            
            # Validate data before saving
            InputValidator.validate_balance(state["balance"])
            
            with open(self.save_file, 'w') as f:
                json.dump(state, f, indent=2)
            
            logger.info(f"Game state saved to {self.save_file}")
            return True
        
        except Exception as e:
            logger.error(f"Error saving game state: {e}")
            return False
    
    def load_game(self, engine: GameEngine) -> bool:
        """Load game state from disk.
        
        Args:
            engine: GameEngine instance to update.
            
        Returns:
            True if successful, False otherwise.
        """
        try:
            if not self.save_file.exists():
                logger.info("No saved game state found")
                return False
            
            with open(self.save_file, 'r') as f:
                state = json.load(f)
            
            # Validate loaded data
            if not isinstance(state, dict):
                raise ValidationError("Invalid game state format")
            
            # Update engine state
            engine.balance = InputValidator.validate_balance(state.get("balance", 100))
            engine.total_spins = int(state.get("total_spins", 0))
            engine.total_winnings = int(state.get("total_winnings", 0))
            engine.total_losses = int(state.get("total_losses", 0))
            
            logger.info(f"Game state loaded from {self.save_file}")
            return True
        
        except ValidationError as e:
            logger.error(f"Validation error loading game state: {e}")
            return False
        
        except Exception as e:
            logger.error(f"Error loading game state: {e}")
            return False
    
    def save_stats(self, stats: Dict[str, Any]) -> bool:
        """Save game statistics.
        
        Args:
            stats: Statistics dictionary.
            
        Returns:
            True if successful, False otherwise.
        """
        try:
            with open(self.stats_file, 'w') as f:
                json.dump(stats, f, indent=2)
            
            logger.info(f"Statistics saved to {self.stats_file}")
            return True
        
        except Exception as e:
            logger.error(f"Error saving statistics: {e}")
            return False
    
    def clear_save_file(self) -> bool:
        """Delete saved game state.
        
        Returns:
            True if successful, False otherwise.
        """
        try:
            if self.save_file.exists():
                self.save_file.unlink()
                logger.info("Saved game state cleared")
            return True
        
        except Exception as e:
            logger.error(f"Error clearing save file: {e}")
            return False

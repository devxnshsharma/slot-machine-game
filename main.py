#!/usr/bin/env python3
"""Main entry point for the slot machine game application.

This is the entry point for running the game. It initializes all components
and starts the game loop.

Usage:
    python main.py
"""

import sys
import logging
import tkinter as tk
from pathlib import Path

# Add src directory to path
sys.path.insert(0, str(Path(__file__).parent))

from src.config.settings import get_game_config, get_log_config
from src.utils.logger import setup_logging
from src.game.controller import GameController


def main() -> int:
    """Main entry point.
    
    Returns:
        Exit code (0 for success, 1 for failure).
    """
    try:
        # Setup logging
        log_config = get_log_config()
        logger = setup_logging(log_config)
        
        logger.info("=" * 60)
        logger.info("Slot Machine Game Starting")
        logger.info("=" * 60)
        
        # Load game configuration
        game_config = get_game_config()
        logger.info(f"Game configuration loaded (Environment: {game_config.ENVIRONMENT.value})")
        
        # Create root window
        root = tk.Tk()
        
        # Create game controller
        controller = GameController(root, game_config)
        
        # Run game
        controller.run()
        
        logger.info("Game closed normally")
        return 0
    
    except Exception as e:
        print(f"CRITICAL ERROR: {e}", file=sys.stderr)
        if 'logger' in locals():
            logger.exception("Fatal error in main")
        return 1


if __name__ == "__main__":
    sys.exit(main())

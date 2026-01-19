"""Game controller - orchestrates game logic and UI."""

import tkinter as tk
from src.game import GameEngine
from src.game.persistence import GameStatePersistence
from src.audio import SoundManager
from src.ui import SlotMachineGUI
from src.config.settings import GameConfig
from src.utils.logger import get_logger
from src.utils.exceptions import GameException, ValidationError


logger = get_logger(__name__)


class GameController:
    """Orchestrates game engine, UI, and audio."""
    
    def __init__(self, root: tk.Tk, config: GameConfig):
        """Initialize game controller.
        
        Args:
            root: Tkinter root window.
            config: GameConfig instance.
        """
        self.root = root
        self.config = config
        
        # Initialize components
        self.engine = GameEngine(config)
        self.persistence = GameStatePersistence(config.DATA_DIR)
        self.audio = SoundManager(enable_audio=config.ENABLE_AUDIO)
        self.gui = SlotMachineGUI(
            root,
            config,
            on_spin_requested=self.handle_spin,
            on_game_over=self.handle_game_over,
        )
        
        # Load game state if available
        self._load_game_state()
        
        # Load audio
        self._load_audio()
        
        logger.info("Game controller initialized")
    
    def _load_game_state(self) -> None:
        """Load saved game state if available."""
        try:
            if self.persistence.load_game(self.engine):
                self.gui.update_balance(self.engine.get_balance())
                self.gui.update_stats(self.engine.get_stats())
                logger.info("Loaded previous game state")
            else:
                logger.info("Starting fresh game")
                self.gui.update_balance(self.engine.get_balance())
        
        except Exception as e:
            logger.error(f"Error loading game state: {e}")
    
    def _load_audio(self) -> None:
        """Load audio files."""
        try:
            # Try to load audio files - gracefully degrade if not found
            self.audio.load_sound("spin", "assets/audio/spin.wav")
            self.audio.load_sound("win", "assets/audio/win.wav")
            logger.info("Audio files loaded")
        
        except Exception as e:
            logger.warning(f"Could not load audio files: {e}")
            self.audio.enabled = False
    
    def handle_spin(self, bet: int) -> None:
        """Handle spin button click.
        
        Args:
            bet: Bet amount.
        """
        try:
            # Update status
            self.gui.update_status("Spinning...", self.config.WARNING_COLOR)
            
            # Play spin sound
            self.audio.play("spin", volume=self.config.AUDIO_VOLUME)
            
            # Perform spin animation
            self._animate_spin(bet)
        
        except ValidationError as e:
            logger.error(f"Validation error: {e}")
            self.gui.update_status(str(e), self.config.ERROR_COLOR)
            self.gui.show_result(False, 0)
            self._reset_for_next_spin()
        
        except GameException as e:
            logger.error(f"Game error: {e}")
            self.gui.update_status(str(e), self.config.ERROR_COLOR)
            self.gui.show_result(False, 0)
            self._reset_for_next_spin()
        
        except Exception as e:
            logger.error(f"Unexpected error during spin: {e}")
            self.gui.update_status("An error occurred", self.config.ERROR_COLOR)
            self._reset_for_next_spin()
    
    def _animate_spin(self, bet: int) -> None:
        """Animate slot spinning and finalize result.
        
        Args:
            bet: Bet amount.
        """
        # Animation loop
        for i in range(self.config.SPIN_ITERATIONS):
            # Generate temp symbols
            temp_symbols = [self.engine._spin_logic()[j] for j in range(3)]
            self.gui.update_slots(temp_symbols)
            
            # Delay between frames
            self.root.after(self.config.SPIN_DELAY_MS)
            self.root.update_idletasks()
        
        # Finalize spin with actual result
        self._finalize_spin(bet)
    
    def _finalize_spin(self, bet: int) -> None:
        """Finalize spin and update UI with result.
        
        Args:
            bet: Bet amount.
        """
        try:
            # Execute actual spin
            result = self.engine.spin(bet)
            
            # Update displays
            self.gui.update_slots(result.symbols)
            self.gui.update_balance(self.engine.get_balance())
            self.gui.update_stats(self.engine.get_stats())
            
            # Show result
            self.gui.show_result(result.is_winner, result.winnings)
            
            # Play win sound if applicable
            if result.is_winner:
                self.audio.play("win", volume=self.config.AUDIO_VOLUME)
            
            # Save game state
            self.persistence.save_game(self.engine)
            
            # Check for game over
            if self.engine.is_game_over():
                self.root.after(2000, self.gui.show_game_over)
            else:
                self._reset_for_next_spin()
        
        except GameException as e:
            logger.error(f"Error in spin finalization: {e}")
            self.gui.update_status(str(e), self.config.ERROR_COLOR)
            self._reset_for_next_spin()
    
    def _reset_for_next_spin(self) -> None:
        """Reset UI for next spin."""
        self.gui.is_spinning = False
        self.gui._enable_controls()
    
    def handle_game_over(self) -> None:
        """Handle game over."""
        logger.info("Game over - exiting")
        self.audio.cleanup()
        self.root.destroy()
    
    def run(self) -> None:
        """Start the game."""
        logger.info("Starting game")
        self.gui.run()

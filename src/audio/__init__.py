"""Audio management module.

Handles sound loading and playback with error handling and graceful degradation.
"""

import os
import pygame
from typing import Dict, Optional
from src.utils.logger import get_logger
from src.utils.exceptions import AudioError
from src.utils.resource_manager import ResourceManager


logger = get_logger(__name__)


class SoundManager:
    """Manages game audio with thread-safe operations and error handling."""
    
    def __init__(self, enable_audio: bool = True):
        """Initialize sound manager.
        
        Args:
            enable_audio: Whether to enable audio playback.
        """
        self.sounds: Dict[str, Optional[pygame.mixer.Sound]] = {}
        self.enabled = enable_audio
        self._initialized = False
        
        if self.enabled:
            self._initialize()
    
    def _initialize(self) -> None:
        """Initialize pygame mixer safely.
        
        Raises:
            AudioError: If initialization fails.
        """
        try:
            logger.info("Initializing Pygame Mixer...")
            
            # Check if mixer is already initialized
            if pygame.mixer.get_init() is None:
                pygame.mixer.init()
            
            self._initialized = True
            logger.info("Pygame Mixer initialized successfully")
        
        except Exception as e:
            logger.error(f"Failed to initialize Pygame Mixer: {e}")
            self.enabled = False
            self._initialized = False
            raise AudioError(f"Audio initialization failed: {e}")
    
    def load_sound(self, name: str, filepath: str) -> bool:
        """Load a sound file safely.
        
        Args:
            name: Sound identifier.
            filepath: Path to sound file.
            
        Returns:
            True if loaded successfully, False otherwise.
        """
        if not self.enabled:
            logger.debug(f"Audio disabled, skipping sound load: {name}")
            return False
        
        try:
            # Validate filepath
            if not isinstance(filepath, str) or not filepath.strip():
                logger.warning(f"Invalid filepath for sound '{name}'")
                return False
            
            path = filepath.strip()
            
            if not os.path.exists(path):
                logger.warning(f"Sound file not found: {name} at {path}")
                self.sounds[name] = None
                return False
            
            if not self._initialized:
                logger.warning(f"Audio not initialized, cannot load {name}")
                return False
            
            # Load sound with error handling
            sound = pygame.mixer.Sound(path)
            self.sounds[name] = sound
            logger.info(f"Loaded sound: {name} from {path}")
            return True
        
        except pygame.error as e:
            logger.error(f"Pygame error loading {name}: {e}")
            self.sounds[name] = None
            return False
        
        except Exception as e:
            logger.error(f"Unexpected error loading {name}: {e}")
            self.sounds[name] = None
            return False
    
    def play(self, name: str, volume: float = 1.0) -> bool:
        """Play a sound with optional volume control.
        
        Args:
            name: Sound identifier.
            volume: Volume level (0.0 to 1.0).
            
        Returns:
            True if played successfully, False otherwise.
        """
        if not self.enabled or not self._initialized:
            return False
        
        try:
            # Validate volume
            volume = max(0.0, min(1.0, volume))
            
            if name not in self.sounds:
                logger.warning(f"Sound not found: {name}")
                return False
            
            sound = self.sounds[name]
            if sound is None:
                logger.debug(f"Sound '{name}' is None, skipping playback")
                return False
            
            sound.set_volume(volume)
            sound.play()
            logger.debug(f"Playing sound: {name} (volume: {volume})")
            return True
        
        except Exception as e:
            logger.error(f"Error playing sound {name}: {e}")
            return False
    
    def stop_all(self) -> None:
        """Stop all playing sounds."""
        if not self.enabled or not self._initialized:
            return
        
        try:
            pygame.mixer.stop()
            logger.debug("Stopped all sounds")
        except Exception as e:
            logger.error(f"Error stopping sounds: {e}")
    
    def cleanup(self) -> None:
        """Clean up audio resources."""
        self.stop_all()
        self.sounds.clear()
        
        try:
            if pygame.mixer.get_init() is not None:
                pygame.mixer.quit()
            logger.info("Audio cleanup completed")
        except Exception as e:
            logger.error(f"Error during audio cleanup: {e}")

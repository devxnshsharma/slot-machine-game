"""Resource management utilities.

Handles file paths, resources, and system paths.
"""

import sys
import os
from pathlib import Path
from typing import Optional
from .logger import get_logger


logger = get_logger(__name__)


class ResourceManager:
    """Manages resource paths and asset loading."""
    
    _base_path: Optional[Path] = None
    
    @classmethod
    def get_base_path(cls) -> Path:
        """Get base path for resources.
        
        Handles both development and PyInstaller bundled environments.
        
        Returns:
            Path to base directory.
        """
        if cls._base_path is not None:
            return cls._base_path
        
        # PyInstaller sets sys._MEIPASS
        if getattr(sys, '_MEIPASS', None):
            base = Path(sys._MEIPASS)
            logger.info(f"Using PyInstaller bundle path: {base}")
        else:
            base = Path(__file__).parent.parent.parent
            logger.info(f"Using development path: {base}")
        
        cls._base_path = base
        return base
    
    @classmethod
    def get_resource_path(cls, relative_path: str) -> Path:
        """Get absolute path to a resource.
        
        Args:
            relative_path: Relative path from base directory.
            
        Returns:
            Absolute path to resource.
            
        Raises:
            FileNotFoundError: If resource doesn't exist.
        """
        base = cls.get_base_path()
        resource_path = base / relative_path
        
        if not resource_path.exists():
            logger.warning(f"Resource not found: {resource_path}")
            raise FileNotFoundError(f"Resource not found: {relative_path}")
        
        return resource_path
    
    @classmethod
    def resource_exists(cls, relative_path: str) -> bool:
        """Check if resource exists.
        
        Args:
            relative_path: Relative path from base directory.
            
        Returns:
            True if resource exists, False otherwise.
        """
        try:
            cls.get_resource_path(relative_path)
            return True
        except FileNotFoundError:
            return False
    
    @classmethod
    def get_audio_path(cls, filename: str) -> Optional[Path]:
        """Get path to audio file.
        
        Args:
            filename: Audio filename.
            
        Returns:
            Path to audio file, or None if not found.
        """
        try:
            return cls.get_resource_path(f"assets/audio/{filename}")
        except FileNotFoundError:
            logger.warning(f"Audio file not found: {filename}")
            return None

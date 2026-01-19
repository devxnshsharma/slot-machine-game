"""Logging configuration and utilities.

Provides centralized logging setup with file and console output.
"""

import logging
import logging.handlers
from pathlib import Path
from typing import Optional
from src.config.settings import LogConfig


_logger_instance: Optional[logging.Logger] = None


def setup_logging(config: Optional[LogConfig] = None) -> logging.Logger:
    """Set up logging configuration.
    
    Args:
        config: LogConfig instance. If None, creates default config.
        
    Returns:
        Configured logger instance.
    """
    global _logger_instance
    
    if config is None:
        config = LogConfig()
    
    logger = logging.getLogger("slot_machine_game")
    logger.setLevel(config.LOG_LEVEL)
    
    # Remove existing handlers
    logger.handlers.clear()
    
    formatter = logging.Formatter(config.LOG_FORMAT, datefmt=config.DATE_FORMAT)
    
    # Console handler
    if config.CONSOLE_OUTPUT:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(config.LOG_LEVEL)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    
    # File handler with rotation
    if config.FILE_OUTPUT:
        config.LOG_DIR.mkdir(parents=True, exist_ok=True)
        log_file = config.LOG_DIR / config.LOG_FILE
        
        file_handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=config.MAX_LOG_SIZE,
            backupCount=config.BACKUP_COUNT,
        )
        file_handler.setLevel(config.LOG_LEVEL)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    _logger_instance = logger
    return logger


def get_logger(name: Optional[str] = None) -> logging.Logger:
    """Get a logger instance.
    
    Args:
        name: Logger name. If None, returns root game logger.
        
    Returns:
        Logger instance.
    """
    if name is None:
        if _logger_instance is None:
            return setup_logging()
        return _logger_instance
    
    return logging.getLogger(f"slot_machine_game.{name}")

"""Input validation utilities.

Provides secure input validation and sanitization.
"""

import re
from typing import Union
from .exceptions import ValidationError


class InputValidator:
    """Validates and sanitizes user input."""
    
    MIN_INT = -2147483648
    MAX_INT = 2147483647
    
    @staticmethod
    def validate_bet(bet: Union[int, str], min_bet: int, max_bet: int) -> int:
        """Validate and convert bet amount.
        
        Args:
            bet: Bet amount (int or string).
            min_bet: Minimum allowed bet.
            max_bet: Maximum allowed bet.
            
        Returns:
            Validated bet amount as integer.
            
        Raises:
            ValidationError: If bet is invalid.
        """
        # Type validation
        if isinstance(bet, str):
            if not bet.strip():
                raise ValidationError("Bet amount cannot be empty")
            
            # Prevent injection attacks
            if not re.match(r"^\d+$", bet.strip()):
                raise ValidationError("Bet must be a positive number")
            
            try:
                bet = int(bet.strip())
            except (ValueError, OverflowError):
                raise ValidationError("Bet amount is too large")
        
        elif not isinstance(bet, int):
            raise ValidationError(f"Bet must be int or str, got {type(bet).__name__}")
        
        # Range validation
        if bet < min_bet or bet > max_bet:
            raise ValidationError(f"Bet must be between {min_bet} and {max_bet}")
        
        return bet
    
    @staticmethod
    def validate_balance(balance: Union[int, float]) -> int:
        """Validate balance amount.
        
        Args:
            balance: Balance to validate.
            
        Returns:
            Validated balance as integer.
            
        Raises:
            ValidationError: If balance is invalid.
        """
        if not isinstance(balance, (int, float)):
            raise ValidationError(f"Balance must be numeric, got {type(balance).__name__}")
        
        if balance < 0:
            raise ValidationError("Balance cannot be negative")
        
        if isinstance(balance, float):
            if balance != int(balance):
                raise ValidationError("Balance must be a whole number")
            balance = int(balance)
        
        if balance > InputValidator.MAX_INT:
            raise ValidationError("Balance exceeds maximum value")
        
        return int(balance)
    
    @staticmethod
    def validate_symbol(symbol: str, valid_symbols: list) -> str:
        """Validate symbol.
        
        Args:
            symbol: Symbol to validate.
            valid_symbols: List of valid symbols.
            
        Returns:
            Validated symbol.
            
        Raises:
            ValidationError: If symbol is invalid.
        """
        if not isinstance(symbol, str):
            raise ValidationError(f"Symbol must be string, got {type(symbol).__name__}")
        
        if symbol not in valid_symbols:
            raise ValidationError(f"Invalid symbol: {symbol}")
        
        return symbol
    
    @staticmethod
    def validate_filename(filename: str, allowed_chars: str = r"^[a-zA-Z0-9._-]+$") -> str:
        """Validate filename for path traversal attacks.
        
        Args:
            filename: Filename to validate.
            allowed_chars: Regex pattern for allowed characters.
            
        Returns:
            Validated filename.
            
        Raises:
            ValidationError: If filename is invalid.
        """
        if ".." in filename or "/" in filename or "\\" in filename:
            raise ValidationError("Invalid filename: path traversal detected")
        
        if not re.match(allowed_chars, filename):
            raise ValidationError("Invalid filename: contains disallowed characters")
        
        return filename

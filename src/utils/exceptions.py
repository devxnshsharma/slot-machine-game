"""Custom exceptions for the slot machine game."""


class GameException(Exception):
    """Base exception for game-related errors."""
    
    def __init__(self, message: str, error_code: str = "GAME_ERROR"):
        """Initialize game exception.
        
        Args:
            message: Error message.
            error_code: Error code for logging/tracking.
        """
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)
    
    def __str__(self) -> str:
        """Return formatted error message."""
        return f"[{self.error_code}] {self.message}"


class ValidationError(GameException):
    """Raised when input validation fails."""
    
    def __init__(self, message: str):
        """Initialize validation error."""
        super().__init__(message, "VALIDATION_ERROR")


class AudioError(GameException):
    """Raised when audio operation fails."""
    
    def __init__(self, message: str):
        """Initialize audio error."""
        super().__init__(message, "AUDIO_ERROR")


class InsufficientFundsError(GameException):
    """Raised when player has insufficient funds."""
    
    def __init__(self, balance: int, required: int):
        """Initialize insufficient funds error."""
        message = f"Insufficient funds. Balance: {balance}, Required: {required}"
        super().__init__(message, "INSUFFICIENT_FUNDS")


class InvalidBetError(GameException):
    """Raised when bet amount is invalid."""
    
    def __init__(self, bet: int, min_bet: int, max_bet: int):
        """Initialize invalid bet error."""
        message = f"Invalid bet: {bet}. Range: {min_bet}-{max_bet}"
        super().__init__(message, "INVALID_BET")


class GameStateError(GameException):
    """Raised when game state is invalid."""
    
    def __init__(self, message: str):
        """Initialize game state error."""
        super().__init__(message, "GAME_STATE_ERROR")

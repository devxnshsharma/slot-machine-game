# API Reference

## GameEngine

Core game logic engine.

### Methods

#### `__init__(config: GameConfig)`
Initialize the game engine with configuration.

**Parameters:**
- `config`: GameConfig instance

**Example:**
```python
from src.game import GameEngine
from src.config.settings import GameConfig

config = GameConfig()
engine = GameEngine(config)
```

---

#### `validate_bet(bet: int) -> int`
Validate bet amount with security checks.

**Parameters:**
- `bet`: Bet amount (int or string)

**Returns:**
- Validated bet amount as integer

**Raises:**
- `ValidationError`: If bet format is invalid
- `InsufficientFundsError`: If insufficient balance
- `InvalidBetError`: If outside allowed range

**Example:**
```python
try:
    validated_bet = engine.validate_bet("50")
except InsufficientFundsError:
    print("Not enough funds!")
```

---

#### `spin(bet: int) -> SpinResult`
Execute a single spin.

**Parameters:**
- `bet`: Bet amount

**Returns:**
- `SpinResult` with symbols, winner status, and winnings

**Raises:**
- `ValidationError`: If bet is invalid
- `InsufficientFundsError`: If insufficient balance

**Example:**
```python
result = engine.spin(50)
if result.is_winner:
    print(f"Won ₹{result.winnings}!")
else:
    print("Better luck next time!")
```

---

#### `get_balance() -> int`
Get current balance.

**Returns:**
- Current balance amount

**Example:**
```python
balance = engine.get_balance()
print(f"Balance: ₹{balance}")
```

---

#### `set_balance(balance: int) -> None`
Set balance (for loading game state).

**Parameters:**
- `balance`: New balance amount

**Raises:**
- `ValidationError`: If balance is invalid

**Example:**
```python
engine.set_balance(100)
```

---

#### `get_stats() -> dict`
Get game statistics.

**Returns:**
- Dictionary with:
  - `balance`: Current balance
  - `total_spins`: Total number of spins
  - `total_winnings`: Total winnings
  - `total_losses`: Total losses
  - `net_winnings`: Net profit/loss
  - `win_rate`: Win rate percentage

**Example:**
```python
stats = engine.get_stats()
print(f"Win rate: {stats['win_rate']:.1f}%")
```

---

#### `is_game_over() -> bool`
Check if game is over (no balance).

**Returns:**
- True if balance is 0, False otherwise

---

#### `reset() -> None`
Reset game state to initial values.

---

## InputValidator

Input validation utilities.

### Static Methods

#### `validate_bet(bet: Union[int, str], min_bet: int, max_bet: int) -> int`
Validate and convert bet amount.

**Parameters:**
- `bet`: Bet amount (int or string)
- `min_bet`: Minimum allowed bet
- `max_bet`: Maximum allowed bet

**Returns:**
- Validated bet amount as integer

**Raises:**
- `ValidationError`: If bet is invalid

---

#### `validate_balance(balance: Union[int, float]) -> int`
Validate balance amount.

**Parameters:**
- `balance`: Balance to validate

**Returns:**
- Validated balance as integer

**Raises:**
- `ValidationError`: If balance is invalid

---

#### `validate_symbol(symbol: str, valid_symbols: list) -> str`
Validate symbol.

**Parameters:**
- `symbol`: Symbol to validate
- `valid_symbols`: List of valid symbols

**Returns:**
- Validated symbol

**Raises:**
- `ValidationError`: If symbol is invalid

---

#### `validate_filename(filename: str) -> str`
Validate filename for path traversal attacks.

**Parameters:**
- `filename`: Filename to validate

**Returns:**
- Validated filename

**Raises:**
- `ValidationError`: If filename is invalid

---

## SoundManager

Audio management system.

### Methods

#### `__init__(enable_audio: bool = True)`
Initialize sound manager.

**Parameters:**
- `enable_audio`: Whether to enable audio (default: True)

**Raises:**
- `AudioError`: If initialization fails

---

#### `load_sound(name: str, filepath: str) -> bool`
Load a sound file safely.

**Parameters:**
- `name`: Sound identifier
- `filepath`: Path to sound file

**Returns:**
- True if loaded successfully, False otherwise

**Example:**
```python
audio = SoundManager()
audio.load_sound("win", "assets/audio/win.wav")
```

---

#### `play(name: str, volume: float = 1.0) -> bool`
Play a sound with optional volume control.

**Parameters:**
- `name`: Sound identifier
- `volume`: Volume level (0.0 to 1.0)

**Returns:**
- True if played successfully, False otherwise

**Example:**
```python
audio.play("win", volume=0.8)
```

---

#### `cleanup() -> None`
Clean up audio resources.

---

## GameConfig

Configuration settings.

### Attributes

- `INITIAL_BALANCE`: Starting balance (default: 100)
- `MIN_BET`: Minimum bet (default: 1)
- `MAX_BET`: Maximum bet (default: 1000)
- `SYMBOLS`: List of symbols
- `PAYOUTS`: Dict of symbol → multiplier
- `SPIN_ITERATIONS`: Animation frames (default: 15)
- `SPIN_DELAY_MS`: Animation delay in ms (default: 100)
- `WINDOW_WIDTH`: Window width (default: 600)
- `WINDOW_HEIGHT`: Window height (default: 600)
- `ENABLE_AUDIO`: Enable audio (default: True)
- `SAVE_GAME_STATE`: Save game state (default: True)
- `DEBUG_MODE`: Debug mode (default: False)

### Methods

#### `get_payout_multiplier(symbol: str) -> float`
Get payout multiplier for a symbol.

**Parameters:**
- `symbol`: The symbol

**Returns:**
- Payout multiplier

**Raises:**
- `ValueError`: If symbol is unknown

---

#### `from_environment() -> GameConfig` (classmethod)
Create config from environment variables.

**Returns:**
- GameConfig instance

---

## GameStatePersistence

Game state persistence layer.

### Methods

#### `__init__(data_dir: Path)`
Initialize persistence layer.

**Parameters:**
- `data_dir`: Directory for storing game state

---

#### `save_game(engine: GameEngine) -> bool`
Save game state to disk.

**Parameters:**
- `engine`: GameEngine instance

**Returns:**
- True if successful, False otherwise

---

#### `load_game(engine: GameEngine) -> bool`
Load game state from disk.

**Parameters:**
- `engine`: GameEngine instance to update

**Returns:**
- True if successful, False otherwise

---

#### `save_stats(stats: Dict[str, Any]) -> bool`
Save game statistics.

**Parameters:**
- `stats`: Statistics dictionary

**Returns:**
- True if successful, False otherwise

---

#### `clear_save_file() -> bool`
Delete saved game state.

**Returns:**
- True if successful, False otherwise

---

## Exceptions

### GameException
Base exception for game-related errors.

**Attributes:**
- `message`: Error message
- `error_code`: Error code for tracking

---

### ValidationError
Raised when input validation fails.

---

### AudioError
Raised when audio operation fails.

---

### InsufficientFundsError
Raised when player has insufficient funds.

---

### InvalidBetError
Raised when bet amount is invalid.

---

### GameStateError
Raised when game state is invalid.

---

## Logger

### Functions

#### `setup_logging(config: Optional[LogConfig] = None) -> logging.Logger`
Set up logging configuration.

**Parameters:**
- `config`: LogConfig instance (optional)

**Returns:**
- Configured logger instance

---

#### `get_logger(name: Optional[str] = None) -> logging.Logger`
Get a logger instance.

**Parameters:**
- `name`: Logger name (optional)

**Returns:**
- Logger instance

**Example:**
```python
from src.utils.logger import get_logger

logger = get_logger(__name__)
logger.info("Information message")
logger.error("Error occurred")
```

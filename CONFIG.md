# Configuration Guide

## Environment Variables

Configure the application behavior using environment variables:

### Debug and Environment

```bash
# Enable debug mode with verbose logging
export DEBUG_MODE=true

# Set game environment (development/testing/production)
export GAME_ENVIRONMENT=production
```

### Audio Settings

```bash
# Enable or disable audio
export ENABLE_AUDIO=true
```

### Logging Settings

```bash
# Set logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
export LOG_LEVEL=INFO
```

## Configuration File

Edit `src/config/settings.py` for default settings:

### Game Mechanics

```python
GameConfig(
    INITIAL_BALANCE=100,        # Starting amount
    MIN_BET=1,                  # Minimum bet
    MAX_BET=1000,               # Maximum bet
    SPIN_ITERATIONS=15,         # Animation frames
    SPIN_DELAY_MS=100,          # Animation speed
)
```

### Symbols and Payouts

```python
GameConfig(
    SYMBOLS=['🍒', '🍉', '🍋', '🔔', '⭐'],
    PAYOUTS={
        '🍒': 2.0,   # 2x multiplier
        '🍉': 4.0,   # 4x multiplier
        '🍋': 6.0,   # 6x multiplier
        '🔔': 8.0,   # 8x multiplier
        '⭐': 20.0,  # 20x multiplier (jackpot)
    },
)
```

### UI Settings

```python
GameConfig(
    WINDOW_WIDTH=600,
    WINDOW_HEIGHT=600,
    PRIMARY_COLOR="#2c3e50",
    ACCENT_COLOR="#e74c3c",
    SUCCESS_COLOR="#2ecc71",
    ERROR_COLOR="#e74c3c",
    WARNING_COLOR="#f1c40f",
)
```

### Security Settings

```python
GameConfig(
    ENABLE_INPUT_VALIDATION=True,
    MAX_LOGIN_ATTEMPTS=5,
    SESSION_TIMEOUT_MINUTES=30,
)
```

### Persistence Settings

```python
GameConfig(
    SAVE_GAME_STATE=True,
    DATA_DIR=Path("data"),
)
```

## Logging Configuration

Configure logging in `src/config/settings.py`:

```python
LogConfig(
    LOG_LEVEL=logging.INFO,
    LOG_FORMAT="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    LOG_DIR=Path("logs"),
    LOG_FILE="slot_machine.log",
    MAX_LOG_SIZE=10 * 1024 * 1024,  # 10MB
    BACKUP_COUNT=5,
    CONSOLE_OUTPUT=True,
    FILE_OUTPUT=True,
)
```

## Running with Different Configurations

### Development
```bash
export GAME_ENVIRONMENT=development
export DEBUG_MODE=true
export LOG_LEVEL=DEBUG
python main.py
```

### Testing
```bash
export GAME_ENVIRONMENT=testing
export LOG_LEVEL=WARNING
python -m pytest tests/
```

### Production
```bash
export GAME_ENVIRONMENT=production
export DEBUG_MODE=false
export LOG_LEVEL=INFO
python main.py
```

## Customization Examples

### Higher Payouts
```python
config = GameConfig(
    PAYOUTS={
        '🍒': 3.0,
        '🍉': 6.0,
        '🍋': 9.0,
        '🔔': 12.0,
        '⭐': 50.0,
    }
)
```

### Stricter Betting
```python
config = GameConfig(
    MIN_BET=10,
    MAX_BET=100,
)
```

### Slower Animation
```bash
SPIN_DELAY_MS=200 python main.py
```

### More Spins in Animation
```python
config = GameConfig(
    SPIN_ITERATIONS=30,
)
```

## Tips

- ✅ Use environment variables for deployment-specific settings
- ✅ Keep development and production configs separate
- ✅ Document any custom configurations
- ✅ Test configuration changes thoroughly
- ✅ Use reasonable defaults for missing values

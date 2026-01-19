# Development Guide

This guide provides information for developers working on the slot machine game.

## Development Setup

### Prerequisites
- Python 3.8+
- pip
- git

### Environment Setup

```bash
# Clone and navigate
git clone <repository-url>
cd slot-machine-game

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies including dev tools
pip install -r requirements.txt
pip install pytest pytest-cov pylint black mypy

# Install in development mode
pip install -e .
```

### Running in Development Mode

```bash
# With debug logging
DEBUG_MODE=true python main.py

# With development environment
GAME_ENVIRONMENT=development python main.py
```

## Project Architecture

### Core Components

1. **GameEngine** (`src/game/__init__.py`)
   - Core slot machine logic
   - Bet validation
   - Spin mechanics
   - State management

2. **SlotMachineGUI** (`src/ui/__init__.py`)
   - Tkinter-based user interface
   - Event handling
   - Display updates

3. **GameController** (`src/game/controller.py`)
   - Orchestrates game and UI
   - Manages audio playback
   - Handles persistence

4. **SoundManager** (`src/audio/__init__.py`)
   - Audio file loading
   - Playback management
   - Error recovery

### Supporting Components

- **Configuration** (`src/config/settings.py`) - Centralized settings
- **Validation** (`src/utils/validators.py`) - Input validation and sanitization
- **Logging** (`src/utils/logger.py`) - Structured logging
- **Persistence** (`src/game/persistence.py`) - Game state storage
- **Exceptions** (`src/utils/exceptions.py`) - Custom exception types

## Code Style

### Python Style Guide
Follow PEP 8 with the following additions:
- Line length: 100 characters
- Use type hints for all function signatures
- Add docstrings to all classes and public methods

### Formatting

```bash
# Format code with black
black src/

# Check code style
pylint src/

# Type checking
mypy src/
```

## Testing

### Running Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=src --cov-report=html

# Run specific test file
python -m pytest tests/test_game.py -v

# Run specific test class
python -m pytest tests/test_game.py::TestGameEngine -v
```

### Writing Tests

```python
import unittest
from src.game import GameEngine

class TestNewFeature(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures."""
        self.config = GameConfig()
        self.engine = GameEngine(self.config)
    
    def test_something(self):
        """Test description."""
        result = self.engine.some_method()
        self.assertEqual(result, expected)
```

### Test Coverage
- Target: 80%+ coverage
- Critical paths: 100% coverage
- UI components: 70%+ coverage

## Logging Best Practices

```python
from src.utils.logger import get_logger

logger = get_logger(__name__)

# Log at appropriate levels
logger.debug("Detailed debug information")
logger.info("General information")
logger.warning("Warning message")
logger.error("Error occurred")
logger.exception("Exception details")  # Includes traceback
```

## Adding New Features

### Step 1: Plan
- Design the feature
- Define interfaces
- Update configuration if needed

### Step 2: Implement
- Write implementation code
- Add comprehensive docstrings
- Include type hints
- Handle errors with custom exceptions

### Step 3: Test
- Write unit tests
- Add integration tests
- Check code coverage
- Test error conditions

### Step 4: Document
- Update README if user-facing
- Add inline comments for complex logic
- Update CHANGELOG

### Step 5: Review
- Code review checklist
- Test coverage verification
- Security review
- Performance check

## Common Tasks

### Adding a New Game Symbol

```python
# 1. Update config
config = GameConfig()
config.SYMBOLS.append('🎯')
config.PAYOUTS['🎯'] = 10.0

# 2. Update tests
self.assertIn('🎯', self.config.SYMBOLS)

# 3. Test payout
multiplier = config.get_payout_multiplier('🎯')
self.assertEqual(multiplier, 10.0)
```

### Adding Configuration Option

```python
# 1. Add to GameConfig
@dataclass
class GameConfig:
    NEW_SETTING: int = 100
    
# 2. Update documentation
# 3. Use in code
value = self.config.NEW_SETTING
```

### Adding Exception Type

```python
# 1. Define in exceptions.py
class NewGameError(GameException):
    def __init__(self, message: str):
        super().__init__(message, "NEW_ERROR")

# 2. Use in code
raise NewGameError("Error message")

# 3. Handle in controller
except NewGameError as e:
    logger.error(f"New error: {e}")
```

## Debugging

### Debug Mode

```bash
# Enable debug logging
DEBUG_MODE=true LOG_LEVEL=DEBUG python main.py
```

### Logging Debug Output

```python
# Add debug logging
logger.debug(f"Variable value: {variable}")
logger.debug(f"Game state: {self.engine.get_stats()}")
```

### Using Python Debugger

```python
import pdb

# Set breakpoint
pdb.set_trace()

# Or use breakpoint() in Python 3.7+
breakpoint()
```

## Performance Tips

1. **Game Loop**: Use tkinter's `after()` instead of sleep
2. **File I/O**: Minimize disk reads/writes
3. **Audio**: Load sounds once, reuse instances
4. **UI Updates**: Batch updates together
5. **Validation**: Cache validation results

## Security Considerations

- ✅ Validate all user input
- ✅ Prevent path traversal attacks
- ✅ Check integer overflow
- ✅ Log security events
- ✅ Handle sensitive data safely
- ✅ Test error conditions

## Release Checklist

- [ ] All tests passing
- [ ] Code coverage adequate
- [ ] Documentation updated
- [ ] Security review complete
- [ ] Performance tested
- [ ] Version bumped
- [ ] Changelog updated
- [ ] README updated
- [ ] Dependencies current

## Troubleshooting

### Audio Not Working
1. Check if pygame mixer initialized
2. Verify audio files exist
3. Check file permissions
4. Review audio error logs

### Game State Not Saving
1. Verify data directory writable
2. Check JSON file format
3. Review persistence logs
4. Check disk space

### Tests Failing
1. Ensure dependencies installed
2. Check Python version (3.8+)
3. Review test logs
4. Run with `-v` flag

## Resources

- [Python Documentation](https://docs.python.org/3/)
- [Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)
- [PEP 8 Style Guide](https://pep8.org/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Type Hints](https://www.python.org/dev/peps/pep-0484/)

## Questions?

Refer to code documentation or open an issue.

# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface Layer                      │
│  ┌──────────────────────────────────────────────────────┐   │
│  │              SlotMachineGUI (Tkinter)               │   │
│  │  - Display balance and slots                        │   │
│  │  - Handle user input                                │   │
│  │  - Animate spinning reels                           │   │
│  │  - Show results and statistics                      │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                           ▲
                           │ Updates & Events
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   Application Layer                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │            GameController (Orchestrator)            │   │
│  │  - Manages game flow                                │   │
│  │  - Coordinates UI and engine                        │   │
│  │  - Handles events                                   │   │
│  │  - Manages audio playback                           │   │
│  │  - Saves/loads game state                           │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
         ▲                    ▲                    ▲
         │                    │                    │
    Game Logic           Audio System        Persistence
         │                    │                    │
         ▼                    ▼                    ▼
┌──────────────────┐  ┌────────────────┐  ┌──────────────────┐
│  GameEngine      │  │ SoundManager   │  │ GameStatePersis- │
│                  │  │                │  │ tence            │
│  - Spin logic    │  │ - Load sounds  │  │                  │
│  - Bet validation│  │ - Play audio   │  │ - Save game      │
│  - Payout calc   │  │ - Error handle │  │ - Load game      │
│  - State mgmt    │  │                │  │ - Save stats     │
└──────────────────┘  └────────────────┘  └──────────────────┘
         ▲                                          ▼
         │                              File System (JSON)
         │
    Validation & Config
         │
┌─────────────────────────────────────────────────────────────┐
│                    Utility Layer                             │
│  ┌────────────────┐  ┌────────────────┐  ┌──────────────┐   │
│  │  InputValidator│  │    Logger      │  │  ResourceMgr │   │
│  │                │  │                │  │              │   │
│  │ - Validation   │  │ - Setup logging│  │ - Paths      │   │
│  │ - Security     │  │ - File rotate  │  │ - Resources  │   │
│  │ - Type checks  │  │ - Formatting   │  │              │   │
│  └────────────────┘  └────────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────────┘
         ▲                    ▲
         │                    │
    Configuration          Exceptions
         │                    │
┌──────────────────────┐  ┌────────────────────┐
│   GameConfig         │  │  Exception Types   │
│   LogConfig          │  │  - GameException   │
│                      │  │  - ValidationError │
│ - Settings           │  │  - AudioError      │
│ - Defaults           │  │  - etc.            │
│ - Validation         │  │                    │
└──────────────────────┘  └────────────────────┘
```

## Data Flow

### Game Flow

```
User clicks SPIN
        ↓
Input validation (bet amount)
        ↓
GameController.handle_spin(bet)
        ↓
GameEngine.spin(bet)
        ├─ Deduct bet from balance
        ├─ Generate random symbols
        ├─ Calculate winnings
        └─ Update game state
        ↓
Play animation in UI
        ↓
SoundManager.play("spin")
        ↓
Display final result
        ↓
SoundManager.play("win") [if winner]
        ↓
GameStatePersistence.save_game()
        ↓
Update UI displays
        ↓
[If game over → show end screen, else ready for next spin]
```

### State Management

```
GameEngine
├─ balance (current funds)
├─ total_spins (lifetime spins)
├─ total_winnings (lifetime wins)
└─ total_losses (lifetime losses)

Saved to: data/game_state.json
Stats saved to: data/stats.json
```

## Module Dependencies

```
main.py
    ├─ GameController
    │   ├─ GameEngine
    │   │   └─ GameConfig
    │   │       └─ Validators
    │   ├─ SlotMachineGUI
    │   │   └─ GameConfig
    │   │       └─ Logger
    │   ├─ SoundManager
    │   │   ├─ pygame
    │   │   ├─ Logger
    │   │   └─ ResourceManager
    │   ├─ GameStatePersistence
    │   │   ├─ GameEngine
    │   │   ├─ Logger
    │   │   └─ Validators
    │   └─ GameConfig
    ├─ GameConfig
    │   └─ LogConfig
    └─ Logger
        └─ LogConfig
```

## Security Architecture

```
Input Validation Layer
├─ Type validation
├─ Range validation
├─ Format validation
└─ Injection prevention

Application Logic
├─ Safe integer arithmetic
├─ State validation
└─ Error recovery

Data Storage
├─ JSON format (plaintext for simplicity)
├─ File permissions
└─ Path validation

Logging & Monitoring
├─ All events logged
├─ Security events tracked
└─ Debug info separated
```

## Error Handling Strategy

```
User Action
    ↓
[Try block]
    ├─ Validation errors → User message
    ├─ Game errors → Log & recover
    ├─ Audio errors → Graceful degrade
    └─ System errors → Log & exit
    ↓
[Catch block]
    └─ Logger.error() + User feedback
    ↓
[Finally block]
    └─ Cleanup resources
```

## Performance Considerations

1. **UI Rendering**: ~100ms per frame
2. **File I/O**: Asynchronous saves (future)
3. **Audio**: Lazy loading, cached playback
4. **Memory**: ~5-10MB typical usage
5. **CPU**: Minimal - mostly event-driven

## Scalability

For future enhancements:

```
Current (Standalone)
    ↓
Phase 2: Web Interface
    └─ RESTful API
    └─ WebSocket multiplayer
    ↓
Phase 3: Cloud Deployment
    └─ Database backend
    └─ User authentication
    └─ Cloud storage
```

## Thread Safety

- Tkinter main thread: All UI operations
- Audio operations: Currently synchronous
- File I/O: Currently synchronous
- Future: Background worker threads for I/O

## Testing Architecture

```
Unit Tests (tests/test_game.py)
├─ GameEngine tests
├─ InputValidator tests
├─ GameConfig tests
└─ Edge cases & error conditions

Integration Tests (future)
├─ UI + Engine
├─ Audio + Manager
└─ Persistence + Engine

System Tests (future)
├─ Full game flow
├─ Performance
└─ Security
```

## Deployment Architecture

```
Development
├─ Local files
├─ File-based persistence
└─ Console logging

Production
├─ Package distribution
├─ Configurable settings
├─ File rotation logging
└─ Error reporting
```

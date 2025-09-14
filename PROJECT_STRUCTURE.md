# Snake and Ladder Game - Project Structure

## 📁 Complete File Structure

```
snake_lader/
├── src/
│   ├── __init__.py
│   ├── main.py                    # Entry point with interactive mode
│   ├── game.py                    # Main game orchestrator
│   │
│   ├── entities/                  # Core game entities
│   │   ├── __init__.py
│   │   ├── position.py           # Position data class
│   │   ├── player.py             # Player entity
│   │   ├── board_piece.py        # Abstract board piece
│   │   ├── snake.py              # Snake implementation
│   │   └── ladder.py             # Ladder implementation
│   │
│   ├── board/                     # Board logic
│   │   ├── __init__.py
│   │   ├── board.py              # Board class
│   │   └── board_factory.py      # Factory pattern for boards
│   │
│   ├── dice/                      # Dice strategies
│   │   ├── __init__.py
│   │   ├── dice_strategy.py      # Abstract dice interface
│   │   ├── standard_dice.py      # Fair dice
│   │   └── weighted_dice.py      # Weighted dice
│   │
│   └── observers/                 # Observer pattern
│       ├── __init__.py
│       ├── observer.py            # Observer interface
│       ├── game_event.py         # Event classes
│       ├── game_event_manager.py # Event manager
│       └── console_observer.py  # Console output
│
├── demo.py                        # Demo script
├── requirements.txt               # Dependencies (none!)
└── README.md                      # Full documentation
```

## 🎯 Module Responsibilities

### Entities (`src/entities/`)
- **Position**: Represents cell positions on the board
- **Player**: Manages player data and position
- **BoardPiece**: Abstract base for snakes/ladders
- **Snake**: Represents a snake that sends players backward
- **Ladder**: Represents a ladder that sends players forward

### Board (`src/board/`)
- **Board**: Manages board state, cell calculations, and player movement
- **BoardFactory**: Factory pattern to create different board configurations

### Dice (`src/dice/`)
- **DiceStrategy**: Abstract interface for dice rolling (Strategy Pattern)
- **StandardDice**: Fair six-sided die
- **WeightedDice**: Customizable weighted probability dice

### Observers (`src/observers/`)
- **Observer**: Abstract observer interface (Observer Pattern)
- **GameEvent**: Data classes for different game events
- **GameEventManager**: Manages observers and notifications
- **ConsoleObserver**: Prints game events to console

### Game (`src/game.py`)
- **Game**: Orchestrates game flow, player turns, win detection

## 🏗️ Design Patterns Applied

### 1. Factory Pattern
**Location**: `src/board/board_factory.py`
- Creates different board configurations
- Methods: `create_default_board()`, `create_compact_board()`, `create_custom_board()`

### 2. Strategy Pattern
**Location**: `src/dice/dice_strategy.py`
- Different dice implementations
- Swap between StandardDice and WeightedDice without changing game code

### 3. Observer Pattern
**Location**: `src/observers/`
- Event-driven architecture
- Multiple observers can track game events
- Extensible for logging, statistics, UI updates

## 🎯 SOLID Principles

### ✅ Single Responsibility Principle (SRP)
- Each class has one clear responsibility
- `Board`: Board state management
- `Game`: Game flow orchestration
- `Player`: Player data management
- `DiceStrategy`: Dice rolling

### ✅ Open/Closed Principle (OCP)
- Open for extension, closed for modification
- New dice types extend `DiceStrategy`
- New board types via factory
- New observers implement `Observer`

### ✅ Liskov Substitution Principle (LSP)
- Derived classes properly substitute base classes
- `StandardDice` and `WeightedDice` interchangeable
- `Snake` and `Ladder` properly substitute `BoardPiece`

### ✅ Interface Segregation Principle (ISP)
- Small, focused interfaces
- `Observer` has single `update()` method
- `DiceStrategy` minimal interface

### ✅ Dependency Inversion Principle (DIP)
- Depend on abstractions, not concretions
- `Game` depends on `DiceStrategy` interface
- `GameEventManager` depends on `Observer` interface
- Factory creates boards without hard-coding

## 🎮 Key Features

1. **Modular Design**: Clear separation of concerns
2. **Extensible**: Easy to add new features
3. **Testable**: Well-defined interfaces
4. **Type Hints**: Full Python type annotations
5. **Docstrings**: Comprehensive documentation
6. **No Dependencies**: Pure Python standard library

## 🚀 How to Run

### Quick Demo
```bash
python demo.py
```

### Interactive Mode
```bash
cd src
python main.py
```

### Programmatic
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path("src")))

from board import BoardFactory
from dice import StandardDice
from entities import Player
from game import Game
from observers import ConsoleObserver

# Create and play game...
```

## 📊 Class Hierarchy

```
Observer (Interface)
└── ConsoleObserver

DiceStrategy (Interface)
├── StandardDice
└── WeightedDice

BoardPiece (Abstract)
├── Snake
└── Ladder

Game
├── Board
│   └── Position Map
├── DiceStrategy
├── Players List
└── GameEventManager
    └── Observers List
```

## 🎯 Design Decisions

1. **Position-based System**: Uses position numbers for simplicity
2. **Factory for Board Creation**: Easy configuration management
3. **Strategy for Dice**: Flexible dice implementations
4. **Observer for Events**: Decoupled event handling
5. **Abstract Base Classes**: Clear contracts for implementers
6. **Immutable Events**: GameEvent as dataclass for thread-safety

## 📝 Testing Ideas

- Unit tests for each class
- Integration tests for game flow
- Mock observers for testing
- Test different board configurations
- Test edge cases (snake bites, ladder climbs, wins)

## 🎓 Learning Outcomes

This implementation demonstrates:
- SOLID principles in practice
- Design patterns (Factory, Strategy, Observer)
- Clean architecture
- Python type hints
- Modular design
- Event-driven programming
- Dependency injection


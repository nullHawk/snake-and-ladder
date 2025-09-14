# Snake and Ladder Game

A well-designed Snake and Ladder game implementation in Python following SOLID principles and design patterns.

## 🎯 Features

- **Modular Design**: Clean separation of concerns with separate modules for entities, board, dice, and observers
- **Design Patterns**: Factory, Strategy, and Observer patterns for extensibility
- **SOLID Principles**: Every principle is applied for maintainability and scalability
- **Flexible Configuration**: Customizable board size, dice types, and player count
- **Event System**: Observer pattern for real-time game event tracking

## 📁 Project Structure

```
snake_lader/
├── src/
│   ├── entities/           # Core game entities
│   │   ├── __init__.py
│   │   ├── position.py     # Position data class
│   │   ├── player.py       # Player entity
│   │   ├── board_piece.py  # Abstract base for snakes/ladders
│   │   ├── snake.py        # Snake entity
│   │   └── ladder.py       # Ladder entity
│   ├── board/              # Board logic
│   │   ├── __init__.py
│   │   ├── board.py        # Board implementation
│   │   └── board_factory.py # Factory pattern for boards
│   ├── dice/               # Dice strategies
│   │   ├── __init__.py
│   │   ├── dice_strategy.py # Abstract dice interface
│   │   ├── standard_dice.py # Fair dice
│   │   └── weighted_dice.py # Weighted dice
│   ├── observers/           # Observer pattern
│   │   ├── __init__.py
│   │   ├── observer.py      # Observer interface
│   │   ├── game_event.py   # Event classes
│   │   ├── game_event_manager.py # Event manager
│   │   └── console_observer.py # Console output
│   ├── game.py             # Main game logic
│   └── main.py             # Entry point
└── README.md
```

## 🎲 Design Patterns Implemented

### 1. **Factory Pattern**
- **Location**: `src/board/board_factory.py`
- **Purpose**: Creates different board configurations
- **Usage**: `BoardFactory.create_default_board()` or `BoardFactory.create_compact_board()`

### 2. **Strategy Pattern**
- **Location**: `src/dice/`
- **Purpose**: Different dice rolling strategies (standard vs weighted)
- **Usage**: Swap between `StandardDice` and `WeightedDice` without changing game logic

### 3. **Observer Pattern**
- **Location**: `src/observers/`
- **Purpose**: Event-driven architecture for game events
- **Usage**: Attach observers to game events for logging, statistics, or UI updates

## 🏗️ SOLID Principles Applied

### 1. **Single Responsibility Principle (SRP)**
- Each class has one reason to change:
  - `Board`: Manages board state and position calculations
  - `Game`: Orchestrates game flow
  - `Player`: Manages player data
  - `DiceStrategy`: Handles dice rolling

### 2. **Open/Closed Principle (OCP)**
- Classes are open for extension, closed for modification:
  - New dice types extend `DiceStrategy`
  - New board configurations extend `BoardFactory`
  - New observers implement `Observer` interface

### 3. **Liskov Substitution Principle (LSP)**
- Derived classes can substitute base classes:
  - `StandardDice` and `WeightedDice` are interchangeable
  - `Snake` and `Ladder` can substitute `BoardPiece`

### 4. **Interface Segregation Principle (ISP)**
- Small, focused interfaces:
  - `Observer` has only one method: `update()`
  - `DiceStrategy` exposes minimal interface
  - `BoardPiece` defines clear contract

### 5. **Dependency Inversion Principle (DIP)**
- Depend on abstractions, not concretions:
  - `Game` depends on `DiceStrategy` interface, not concrete dice
  - `GameEventManager` depends on `Observer` interface
  - Board creation through factory pattern

## 🚀 Usage

### Run the Demo Game

```powershell
python demo.py
```

This runs an automated game with 3 players to demonstrate the game in action.

### Run the Interactive Game

```powershell
cd src
python main.py
```

The interactive mode allows you to:
- Choose board size (10x10 or 6x6)
- Configure number of players (2-4)
- Select dice type (standard or weighted)

### Run Auto Game from Demo

The `demo.py` script shows an automated game in action.

### Programmatic Usage

```python
import sys
from pathlib import Path

# Add src to path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from board import BoardFactory
from dice import StandardDice
from entities import Player
from game import Game
from observers import ConsoleObserver

# Create board
board = BoardFactory.create_default_board()

# Create players
players = [
    Player(id=1, name="Alice"),
    Player(id=2, name="Bob"),
]

# Create dice
dice = StandardDice()

# Create game
game = Game(board, players, dice)

# Attach observer
observer = ConsoleObserver()
game.attach_observer(observer)

# Start and play
game.start()
while not game.is_game_over():
    game.play_turn()

print(f"Winner: {game.get_winner().name}")
```

## 🎮 Game Rules

1. Players take turns rolling the dice
2. Players move forward by the dice value
3. Landing on a snake's head: slide down to the tail
4. Landing on a ladder's bottom: climb up to the top
5. First player to reach the final cell wins

## 🔧 Extensibility

### Adding Custom Dice

```python
class SpecialDice(DiceStrategy):
    def roll(self) -> int:
        # Your custom logic
        pass
    
    def get_max_value(self) -> int:
        return 6
```

### Adding Custom Observers

```python
class StatsObserver(Observer):
    def __init__(self):
        self.stats = {}
    
    def update(self, event):
        # Track statistics
        pass
```

### Creating Custom Boards

```python
from src.board import BoardFactory
from src.entities import Snake, Ladder, Position

custom_snakes = [Snake(Position(0, 0, 50), Position(0, 0, 5))]
custom_ladders = [Ladder(Position(0, 0, 10), Position(0, 0, 30))]

board = BoardFactory.create_custom_board(
    size=10,
    snakes=custom_snakes,
    ladders=custom_ladders
)
```

## 📊 Example Game Flow

```
Game Started!
==================================================

Alice rolled: 4
Alice moved from 1 to 5
Alice rolled: 6
Alice moved from 5 to 11
🪜 Alice climbed a ladder! Moved to position 42
Bob rolled: 5
Bob moved from 1 to 6
Bob rolled: 1
Bob moved from 6 to 7
...

🎉 Alice WINS! 🎉
```

## 🛠️ Requirements

- Python 3.7+
- No external dependencies (uses only standard library)

## 📝 Key Classes

| Class | Responsibility |
|-------|---------------|
| `Game` | Orchestrates game flow |
| `Board` | Manages board state and positions |
| `Player` | Represents a game player |
| `DiceStrategy` | Abstract dice interface |
| `BoardPiece` | Base for snakes and ladders |
| `GameEventManager` | Manages observers and events |

## 🎯 Design Decisions

1. **Factory Pattern for Board Creation**: Makes it easy to create different board configurations
2. **Strategy Pattern for Dice**: Allows swapping dice implementations without code changes
3. **Observer Pattern for Events**: Enables multiple observers (logging, UI, statistics)
4. **Abstract Base Classes**: Provides contracts for implementers
5. **Position-based System**: Uses position numbers for simplicity and clarity

## 🔍 Testing Ideas

You can extend this implementation with:
- Unit tests for each class
- Integration tests for game flow
- Mock observers for testing events
- Test different board configurations

## 📚 Further Reading

- [SOLID Principles](https://en.wikipedia.org/wiki/SOLID)
- [Design Patterns](https://en.wikipedia.org/wiki/Design_Patterns)
- [Observer Pattern](https://en.wikipedia.org/wiki/Observer_pattern)
- [Factory Pattern](https://en.wikipedia.org/wiki/Factory_method_pattern)
- [Strategy Pattern](https://en.wikipedia.org/wiki/Strategy_pattern)


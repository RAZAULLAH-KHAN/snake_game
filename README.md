# Snake Game 🐍

A classic Snake game built with Python and Pygame. Eat the red dots to grow your snake, avoid hitting walls and yourself!

## Features

- **Classic Gameplay** - Play the timeless snake game with smooth controls
- **Score System** - Earn 10 points for each food eaten
- **Game Save** - Resume your saved game or start a new one
- **Real Snake Mechanics** - Snake grows continuously as it eats food
- **Collision Detection** - Game ends only when hitting walls or yourself

## Controls

- **Arrow Keys** - Move the snake (Up, Down, Left, Right)
- **N** - New Game (from menu)
- **R** - Resume Game (from menu)
- **SPACE** - Go back to menu after game over
- **ESC** - Quit the game

## Installation

### Requirements
- Python 3.7 or higher
- Pygame

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/snake_game.git
cd snake_game
```

2. Create a virtual environment:
```bash
python -m venv .venv
```

3. Activate the virtual environment:

**On Windows:**
```bash
.venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source .venv/bin/activate
```

4. Install dependencies:
```bash
pip install pygame
```

## Running the Game

```bash
python snake_game.py
```

## Game Rules

- The snake starts in the center of the screen
- Use arrow keys to navigate the snake
- Eat the red food to grow and increase your score
- Game ends if the snake hits a wall or itself
- Press SPACE to return to the menu after game over
- You can resume your last game or start fresh

## Score System

- Each food eaten = 10 points
- Try to get the highest score possible!

## Game States

1. **Start Menu** - Choose to play a new game or resume
2. **Playing** - Navigate the snake and eat food
3. **Game Over** - View your score and choose to continue

## File Structure

```
snake_game/
├── snake_game.py      # Main game file
├── README.md          # This file
├── .gitignore         # Git ignore file
└── requirements.txt   # Python dependencies
```

## Troubleshooting

**"pygame not found"** - Make sure you've installed pygame:
```bash
pip install pygame
```

**Game window won't open** - Ensure pygame is properly installed and you're using a compatible Python version.

## Future Enhancements

- [ ] Difficulty levels (speed increases)
- [ ] High score leaderboard
- [ ] Sound effects
- [ ] Different game modes
- [ ] Power-ups
- [ ] Obstacles

## License

This project is open source and available under the MIT License.

## Author

Created as a fun Python learning project!

## Contributing

Feel free to fork this project and submit pull requests with improvements!

---

Enjoy the game! 🎮

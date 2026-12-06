# Hamza Jump

Hamza Jump is a small 2D game I built with Python and Pygame to learn how games work. You move left and right, jump over incoming obstacles, and try to survive as long as possible. The longer you stay in the game, the higher your score and the faster the obstacles move.

## Why I built it

This was my first attempt at making a game with Pygame. I used AI heavily because I was new to game development and needed help figuring out how to implement the mechanics. My goal was to get hands-on experience and understand how keyboard input, movement, physics, and collision detection fit together in a game loop.

## What I learned

- **The game loop** — how a game reads keyboard input, updates the player and obstacles, and redraws the screen each frame.
- **Movement and jump physics** — how an upward starting velocity makes the player jump, and how gravity brings them back down.
- **Delta time** — how the time elapsed between frames affects movement and scoring.
- **Collision detection** — how Pygame masks detect overlap between the visible parts of the player and obstacle sprites.
- **Game state** — how a collision ends the run and how restarting resets the score, player position, and obstacles.

## Controls

| Key | Action |
| --- | --- |
| Left and right arrow keys | Move |
| Space | Jump |
| R | Restart after game over |

## Run locally

Install Python, then run these commands in a terminal.

```bash
git clone https://github.com/sdSadi/Pygame-Project.git
cd Pygame-Project
python -m pip install pygame
python main.py
```

Run `main.py` from the project folder so Pygame can find the images, sounds, and font.

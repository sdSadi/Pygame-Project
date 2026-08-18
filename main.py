import pygame
from pygame import mixer # For music

pygame.init() # Initialize all pygame modules
clock = pygame.time.Clock() # Control and count the frame rate

# WINDOW MANIPULATION
screen = pygame.display.set_mode((1120,630)) # set window size
pygame.display.set_caption("HAMZA JUMP") # Window title
icon = pygame.image.load('1-icon.png') # Load window icon
pygame.display.set_icon(icon) # Set icon

# Background
background = pygame.image.load('1-background.png').convert_alpha() # Load background image
background = pygame.transform.scale(background, (1120,630)) # Resize to fit the window
mixer.music.load('2-background.mp3') # Load background music
mixer.music.play(-1) # Play music in a loop

# Game over
gameOver = pygame.font.Font('3-font.ttf', 64) # Load and size font
restart = pygame.font.Font('3-font.ttf', 16)
overPlaying = False # To play the game over sound once

# Restart game
def reset():
    # Set everything to default
    global score, timed, obstSpeed, collision, overPlaying
    score = 0
    timed = 0
    obstSpeed = 100
    collision = False
    overPlaying = False

    # Reset player state
    p1.playerX = 64
    p1.playerY = 527
    p1.playerSpeed = 0
    p1.playerXchange = 0
    p1.jumping = False

    # Reset obstacles
    startX = 1120
    for i in range(len(obstacles)):
        obstacles[i].x = startX + i * obstGap

# Scoreboard
global score
global timed
timed = 0 # Score based on change in time(delta time)
score = 0
scoreFont = pygame.font.Font('3-font.ttf', 32)

# Obstacle speed
obstSpeed = 100
obstAcc = 20
maxSpeed = 900
obstGap = 700

# Dsiplay score
def displayFont(newScore):
    scoreText = scoreFont.render(f"Score {newScore}", True, (255,255,255))
    screen.blit(scoreText, (32, 32))

# Grids (for development purpose only)
def grid():
    blocks = 64 # Grid squares dimension

    for x in range(0,1120,blocks):
        for y in range(0,630,blocks):
            rect = pygame.Rect(x, y, blocks, blocks)
            pygame.draw.rect(screen, (0, 0, 0), rect, 1)

# Player class
class Player:
    def __init__(self):
        # Initial Player position
        self.playerImg = pygame.image.load('1-player.png').convert_alpha()
        self.playerImg = pygame.transform.scale(self.playerImg, (64,64))
        self.playerX = 64
        self.playerY = 527
        self.playerXchange = 0 # Horizontal movement speed

        #Player jumping physics
        self.jumping = False
        self.playerGravity = 3000 # Always pulls the player down
        self.playerVelocity = 900 # Initialize jump speed
        self.playerSpeed = 0 # Current speed

    # Draw the player on the screen
    def loadPlayer(self):
        screen.blit(self.playerImg, (self.playerX, self.playerY))
    
    # Control movement
    def movement(self,dt):
        # Moving left or right
        self.playerX += self.playerXchange * 500 * dt # Horizontal movement
        
        # Keep player in bounds
        if self.playerX > 1056:
            self.playerX = 1056
        if self.playerX < 0:
            self.playerX = 0

        # Jumping
        if self.jumping:
            self.playerSpeed += self.playerGravity * dt # gravity * time = speed
            self.playerY += self.playerSpeed * dt       # speed * time = distance
            if self.playerY >= 527:                     # new position = initial position + distance
                self.playerY = 527 # Makes sure player at ground level
                self.playerSpeed = 0
                self.jumping = False # Jumping state

# Obstacle class
class Obstacle:
    # Initialise obstacle position
    def __init__(self, x):
        self.obstImg = pygame.image.load('1-obstacle.png')
        self.x = x
        self.y = 527

    # Draw on screen
    def loadObstacle(self):
        screen.blit(self.obstImg,(self.x,self.y))

    # Increase speed
    def acceleracte(self,dt):
        global obstSpeed
        if not collision: # Only move if game is running
            obstSpeed += obstAcc * dt
            self.x -= obstSpeed * dt
            for obst in obstacles:

                # Keep all distance equal
                if obst.x < -64: # Incase obstacle moves left
                    position = []           
                    for ob in obstacles:
                        position.append(ob.x)
                    furthestX = max(position) # Set it back to right
                    self.x = furthestX + obstGap # Ensure the gap in between is fixed (700pxl)
# Check collison
def collide(plyr, obst):
    # Special module called 'mask' that allows pixel perfect collision detection
    playerMask = pygame.mask.from_surface(plyr.playerImg)
    obstMask = pygame.mask.from_surface(obst.obstImg)

    offset = (obst.x - plyr.playerX, obst.y - plyr.playerY)

    collsionPoint = playerMask.overlap(obstMask, offset)

    if collsionPoint: 
        return True
    else:
        return False

# Player instance
p1 = Player()

# Multiple instances of obstacle
obstacles = []
startX = 1120
for i in range(3):
    x = startX + i * obstGap
    obst = Obstacle(x)
    obstacles.append(obst) 

# GAME LOOP
running = True
while running:

    collision = False # Initial state when game starts
    for obst in obstacles: # Checks if player collide
        if collide(p1,obst):
            collision = True
            break

    # time in seconds for time between updating each frame
    dt = clock.tick(60)/1000

    # Add score
    timed += dt
    if not collision:
        if timed >= 0.1:
            score += 1
            timed -= 0.1

    # draw the bacckground
    screen.blit(background,(0,0))

    # Window open till you close it   
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # Quit game when the cross is pressed
            running = False
        
        # movement control
        if not collision:
            if event.type == pygame.KEYDOWN: # Key is pressed
                if event.key == pygame.K_LEFT: # Left movment
                    p1.playerXchange = -0.5
                if event.key == pygame.K_RIGHT: # Right movement
                    p1.playerXchange = 0.5
                if event.key == pygame.K_SPACE: # Jump
                    if not p1.jumping: # Checks if player is on the floor yet
                        jumpSound = mixer.Sound('2-jump.mp3') 
                        jumpSound.play() # Play jumps sound effect
                        p1.jumping = True # Jump state activate
                        p1.playerSpeed = -p1.playerVelocity # Set the jumping speed
            # default when released 
            if event.type == pygame.KEYUP: # Kye released
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    p1.playerXchange = 0
        # Restart game after collision
        if collision and event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_r:
                mixer.music.play(-1) # Play music again
                reset()

    # Check collision    
    if collision:
        mixer.music.stop() # Stop background music
        if not overPlaying:        
            overSound = mixer.Sound('2-game-over.mp3')
            overSound.play()
            overPlaying = True # Ensures sound effect played only once
        overText = gameOver.render("GAME OVER", True, (255,255,255))
        screen.blit(overText, (270, 243))
        restartText = restart.render("Press  R  to  restart...", True, (255,255,255))
        screen.blit(restartText, (410,360))
    else:
        newSpeed = obstSpeed + obstAcc * dt # Keep increasing frame
        if newSpeed > maxSpeed: # Set maximum speed
            obstSpeed = maxSpeed
        else:
            obstSpeed = newSpeed     

    #grid() # Uncomment when changing positions of game objects

    displayFont(score) # Display score

    p1.loadPlayer() # Display player
    for obst in obstacles: # Display multiple obstacles
        obst.loadObstacle()

    if not collision: # Stop all movements if collision occurs
        p1.movement(dt)
        for obst in obstacles:
            obst.acceleracte(dt)

    pygame.display.update() # Update display with everything drawn
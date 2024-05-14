# Running Man Game - 2024
import pygame
from sys import exit
from random import randint, choice


# Define Player class inheriting from pygame.sprite.Sprite
class Player(pygame.sprite.Sprite):
    def __init__(self):  # Initialize Player object
        super().__init__()  # Call the constructor of the parent class (pygame.sprite.Sprite)
        # Load player walking images
        player_walk_1 = pygame.image.load('graphics/player/player_walk_1.png').convert_alpha()
        player_walk_2 = pygame.image.load('graphics/player/player_walk_2.png').convert_alpha()
        # Create a list [] to store player walking images
        self.player_walk = [player_walk_1, player_walk_2]
        self.player_index = 0  # Set initial player index for animation
        # Load player jump image
        self.player_jump = pygame.image.load('graphics/player/jump.png').convert_alpha()

        self.image = self.player_walk[self.player_index]  # Set initial image and rectangle for player
        self.rect = self.image.get_rect(midbottom=(80, 300))
        self.gravity = 0  # Initialize gravity for player

        self.jump_sound = pygame.mixer.Sound('audio/jump.mp3')  # Load jump sound effect for player
        self.jump_sound.set_volume(0.5)  # Set volume for the jump sound

    def player_input(self):  # Method to handle player input
        keys = pygame.key.get_pressed()  # Get the state of all keyboard keys
        # Check if SPACE key is pressed and player is on the ground
        if keys[pygame.K_SPACE] and self.rect.bottom >= 300:
            self.gravity = -20  # Apply upward velocity to stimulate jumping
            self.jump_sound.play()  # Play jump sound effect

    def apply_gravity(self):  # Method to apply gravity to player
        self.gravity += 1  # Increment gravity
        self.rect.y += self.gravity  # Update player's vertical position based on gravity
        # Limit player's vertical position to the ground level
        if self.rect.bottom >= 300:
            self.rect.bottom = 300

    def animation_state(self):  # Method to handle player animation
        if self.rect.bottom < 300:  # Check if player is in jumping state
            self.image = self.player_jump  # Set player's image to jump image
        else:
            self.player_index += 0.1  # Update player's index for walking animation
            if self.player_index >= len(self.player_walk):  # Loop animation index if it exceeds the number of frames
                self.player_index = 0
            self.image = self.player_walk[int(self.player_index)]  # Set player's image based on animation index

    def update(self):  # Method to update player's state
        self.player_input()  # Handle player input
        self.apply_gravity()  # Apply gravity to player
        self.animation_state()  # Update player's animation state


# Define Obstacle class inheriting from pygame.sprite.Sprite
class Obstacle(pygame.sprite.Sprite):
    def __init__(self, type):  # Initialize Obstacle object
        super().__init__()  # Call the constructor of the parent class (pygame.sprite.Sprite)

        if type == 'fly':  # Check obstacle type and load corresponding images
            fly_1 = pygame.image.load('graphics/Fly/Fly1.png').convert_alpha()
            fly_2 = pygame.image.load('graphics/Fly/Fly2.png').convert_alpha()
            self.frames = [fly_1, fly_2]  # Create a list to store obstacle frames
            y_pos = 210  # Set initial vertical position for flying obstacle
        else:
            snail_1 = pygame.image.load('graphics/snail/snail1.png').convert_alpha()
            snail_2 = pygame.image.load('graphics/snail/snail2.png').convert_alpha()
            self.frames = [snail_1, snail_2]  # Create a list of store obstacle frames
            y_pos = 300  # Set initial vertical position for snail obstacle

        self.animation_index = 0  # Initialize animation index for obstacle
        self.image = self.frames[self.animation_index]  # Set initial image for obstacle
        self.rect = self.image.get_rect(midbottom=(randint(900, 1100), y_pos))  # Set initial rectangle

    def animation_state(self):  # Method to handle obstacle animation
        self.animation_index += 0.1  # Update animation index
        if self.animation_index >= len(self.frames):  # Loop animation index it exceeds the number of frames
            self.animation_index = 0
        self.image = self.frames[int(self.animation_index)]  # Set obstacle's image based on animation index

    def update(self):  # Method to update obstacle's state
        self.animation_state()  # Update to obstacle's animation state
        self.rect.x -= 6  # Move obstacles horizontally
        self.destroy()  # Destroy obstacle if it goes off the screen

    def destroy(self):  # Method to destroy obstacle if it goes off the screen
        if self.rect.x <= -100:
            self.kill()


def display_score():  # Define function to display score on the screen
    current_time = int(pygame.time.get_ticks() / 1000) - start_time  # Calculate current score based on game time
    score_surf = test_font.render(f'Score: {current_time}', False, (64, 64, 64))  # Render Score Surface
    score_rect = score_surf.get_rect(center=(400, 50))  # Get rectangle for score surface
    screen.blit(score_surf, score_rect)  # Draw score surface on the screen
    return current_time  # Return current score


def obstacle_movement(obstacle_list):  # Define function to handle obstacle movement
    if obstacle_list:  # Check if the obstacle list is not empty
        for obstacle_rect in obstacle_list:  # Iterate through each obstacle rectangle in the list
            obstacle_rect.x -= 5  # Move the obstacle rectangle to the left by 5 pixels

            if obstacle_rect.bottom == 300:  # Check if the obstacle is on the ground level
                screen.blit(snail_surf, obstacle_rect)  # Display the snail obstacle on the screen
            else:
                screen.blit(fly_surf, obstacle_rect)  # Display the fly obstacle on the screen if it's not on the ground
        # Remove obstacles that are out of the screen
        obstacle_list = [obstacle for obstacle in obstacle_list if obstacle.x > -100]

        return obstacle_list  # Return the updated obstacle list
    else:
        return []  # Return an empty list if there are no obstacles


def collisions(player, obstacles):  # Define function to check collisions between player and obstacles
    if obstacles:  # Check if there are obstacles present
        for obstacle_rect in obstacles:  # Iterate through each obstacle rectangle
            if player.colliderect(obstacle_rect):  # Check for collision between player and obstacle
                return False  # Return False if collision detected
    return True  # Return True if no collision detected


def collision_sprite():  # Define function to check collision between player and obstacle group
    # Check collision between player sprite and obstacle group
    if pygame.sprite.spritecollide(player.sprite, obstacle_group, False):
        obstacle_group.empty()  # Empty the obstacle group if no collision detected
        return False  # Return False if collision detected
    else:
        return True  # Return True if no collision detected


def player_animation():  # Define function for player animation
    global player_surf, player_index  # Access global variable

    if player.rect.bottom < 300:  # Check if the player is jumping
        player_surf = player.player_jump  # Set player surface to jump image
    else:
        player.player_index += 0.1  # Increment player index for animation
        # Check if player index exceeds the number of animation frames
        if player.player_index >= len(player.player_walk):
            player.player_index = 0  # Reset player index to start animation from the beginning
        player_surf = player.player_walk[int(player.player_index)]  # Set player surface to current animation frame


pygame.init()  # Initialize pygame module

screen = pygame.display.set_mode((800, 400))  # Create a display window with dimensions 800x400 pixels
pygame.display.set_caption('Running Man')  # Set the title for the display window

clock = pygame.time.Clock()  # Create a clock object to control the frame rate

test_font = pygame.font.Font('font/Pixeltype.ttf', 50)  # Load a font for displaying text

game_active = False  # Set the game state to inactive
start_time = 0  # Initialize the start time of the game
score = 0  # Initialize the player's score

bg_music = pygame.mixer.Sound('audio/music.wav')  # Load background music
bg_music.play(loops=-1)  # Play the background music in a loop

# Groups
player = pygame.sprite.GroupSingle()  # Create a group for the player sprite
player.add(Player())  # Add a player sprite to the group

obstacle_group = pygame.sprite.Group()  # Create a group of obstacles

sky_surface = pygame.image.load('graphics/Sky.png').convert()  # Load sky image
ground_surface = pygame.image.load('graphics/ground.png').convert()  # Load ground image

# Snail
snail_frame_1 = pygame.image.load('graphics/snail/snail1.png').convert_alpha()  # Load snail frame 1
snail_frame_2 = pygame.image.load('graphics/snail/snail2.png').convert_alpha()  # Load snail frame 2
snail_frames = [snail_frame_1, snail_frame_2]  # Create a list of snail frames
snail_frame_index = 0  # Initialize the index for the current snail frame
snail_surf = snail_frames[snail_frame_index]  # Set the current snail surface to the first frame

# Fly
fly_frame1 = pygame.image.load('graphics/fly/fly1.png').convert_alpha()  # Load fly frame 1 image
fly_frame2 = pygame.image.load('graphics/fly/fly2.png').convert_alpha()  # Load fly frame 2 image
fly_frames = [fly_frame1, fly_frame2]  # Create a list of fly frames
fly_frame_index = 0  # Initialize the index for the current fly frame
fly_surf = fly_frames[fly_frame_index]  # Set the current fly surface to the first frame

obstacle_rect_list = []  # Initialize a list to store obstacle rectangle

player_walk_1 = pygame.image.load('graphics/player/player_walk_1.png').convert_alpha()  # Load player walk frame 1 image
player_walk_2 = pygame.image.load('graphics/player/player_walk_2.png').convert_alpha()  # Load player walk frame 2 image
player_walk = [player_walk_1, player_walk_2]  # Create a list of player walk frames
player_index = 0  # Initialize the index for the current player frame
player_jump = pygame.image.load('graphics/player/jump.png').convert_alpha()  # Load player jump image

player_surf = player_walk[player_index]  # Set the current player surface to the first walk frame
player_rect = player_surf.get_rect(midbottom=(80, 300))  # Set the initial position of the player
player_gravity = 0  # Initialize the player's vertical velocity

# Intro screen
player_stand = pygame.image.load('graphics/player/player_stand.png').convert_alpha()  # Load player stand image
player_stand = pygame.transform.rotozoom(player_stand, 0, 2)  # Rotate and scale the player and player stand image
player_stand_rect = player_stand.get_rect(center=(400, 200))  # Set the position of the player stand image

game_name = test_font.render('Pixel Runner', False, (111, 196, 169))  # Render the game name text
game_name_rect = game_name.get_rect(center=(400, 80))  # Set the position of the game name text

game_message = test_font.render('Press SPACE BAR to run', False, (111, 196, 169))  # Render the game message text
game_message_rect = game_message.get_rect(center=(400, 330))  # Set the position of the game message text

game_author_name = test_font.render('by HY', False, (55, 93, 84))  # Render the game author name text
game_author_name_rect = game_name.get_rect(center=(769, 370))  # Set the position of the game author name text

# Timer
obstacle_timer = pygame.USEREVENT + 1  # Define the obstacle_timer event
pygame.time.set_timer(obstacle_timer, 1500)  # Initialize the timer with a delay of 1500 milliseconds

snail_animation_timer = pygame.USEREVENT + 2  # Define the snail_animation_timer event
pygame.time.set_timer(snail_animation_timer, 500)  # Initialize the timer with a delay of 500 milliseconds

fly_animation_timer = pygame.USEREVENT + 3  # Define the fly_animation_timer event
pygame.time.set_timer(fly_animation_timer, 200)  # Initialize the timer with a delay of 200 milliseconds

while True:  # Main game loop
    for event in pygame.event.get():  # Iterate over all pygame events
        if event.type == pygame.QUIT:  # Check if the user quits the game
            pygame.quit()  # Quit pygame
            exit()  # Exit the program

        if game_active:  # Check if the game is active
            if event.type == pygame.MOUSEBUTTONDOWN:  # Check if the user clicks the mouse
                # Check if the player is clicked and on the around
                if player_rect.collidepoint(event.pos) and player_rect.bottom >= 300:
                    player_gravity = -20  # Set the player's vertical velocity for jumping

            if event.type == pygame.KEYDOWN:  # Check if a key is pressed
                # Check if the space bar is spaces and the player is on the ground
                if event.key == pygame.K_SPACE and player_rect.bottom >= 300:
                    player_gravity = -20  # Set the player's vertical velocity for jumping
        else:
            # Check if the space bar is pressed to start the game
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True  # Set the game state to active

                start_time = int(pygame.time.get_ticks() / 1000)  # Record the start time of the game

        if game_active:  # Check if the game is active
            if event.type == obstacle_timer:  # Check if it's time to spawn a new obstacle
                obstacle_group.add(
                    Obstacle(choice(['fly', 'snail', 'snail', 'snail'])))  # Add a new obstacle to the obstacle group

            if event.type == snail_animation_timer:  # Check if it's time to animate the snail
                if snail_frame_index == 0:  # Check the current fly frame index
                    snail_frame_index = 1  # Set the next fly frame index
                else:
                    snail_frame_index = 0
                snail_surf = snail_frames[snail_frame_index]  # Set the current fly surface based on the frame index

            if event.type == fly_animation_timer:  # Check if it's time to animate the fly
                if fly_frame_index == 0:  # Check the current fly frame index
                    fly_frame_index = 1  # Set the next fly frame index
                else:
                    fly_frame_index = 0
                fly_surf = fly_frames[fly_frame_index]  # Set the current fly surface based on the frame index

    if game_active:  # Check if the game is active
        screen.blit(sky_surface, (0, 0))  # Draw the sky background
        screen.blit(ground_surface, (0, 300))  # Draw the ground background

        score = display_score()  # Update and display the player's score

        # Player
        player.draw(screen)  # Draw the player sprite on the screen
        player.update()  # Update the player sprite's position and animation

        obstacle_group.draw(screen)  # Draw the obstacle on the screen
        obstacle_group.update()  # Update the position and animation of the obstacles

        # collision
        game_active = collision_sprite()  # Check for collisions between the player and obstacles

    else:  # If the game is not active
        screen.fill((94, 129, 162))  # Fill the screen with a blue color

        screen.blit(player_stand, player_stand_rect)  # Draw the player standing on the screen
        obstacle_rect_list.clear()  # Clear the list of obstacle rectangles
        player_rect.midbottom = (80, 300)  # Set the player's position to the bottom left
        player_gravity = 0  # Reset the player's vertical velocity

        score_message = test_font.render(f'Your score: {score}', False, (111, 196, 169))  # Render the score message
        score_message_rect = score_message.get_rect(center=(400, 330))  # Set the position of the score message

        screen.blit(game_name, game_name_rect)  # Draw the game name on the screen
        screen.blit(game_author_name, game_author_name_rect)  # Draw the game author name on the screen

        if score == 0:  # If the score is zero
            screen.blit(game_message, game_message_rect)  # Display the game message
        else:  # If the score is not zero
            screen.blit(score_message, score_message_rect)  # Display the score message

    pygame.display.update()  # Update the display
    clock.tick(60)  # Cap the frame rate at 60 frames per second

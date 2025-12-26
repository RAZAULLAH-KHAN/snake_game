import pygame
import random
from enum import Enum
from collections import deque
import sys

# Initialize Pygame
pygame.init()

# Constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE
FPS = 10

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)

class Direction(Enum):
    """Enum for snake movement directions"""
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

class Food:
    """Class to manage food position"""
    def __init__(self, snake=None):
        self.snake = snake
        self.position = self.generate_position()
    
    def generate_position(self):
        """Generate random food position that doesn't overlap with snake"""
        while True:
            pos = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            if self.snake is None or pos not in self.snake.body:
                return pos
    
    def respawn(self):
        """Respawn food at a new location"""
        self.position = self.generate_position()
    
    def draw(self, screen):
        """Draw food on screen"""
        x, y = self.position
        pygame.draw.rect(screen, RED, (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE))

class Snake:
    """Class to manage snake body and movement"""
    def __init__(self):
        self.body = deque([(GRID_WIDTH // 2, GRID_HEIGHT // 2)])
        self.direction = Direction.RIGHT
        self.next_direction = Direction.RIGHT
        self.should_grow = False
    
    def change_direction(self, new_direction):
        """Change snake direction (with validation to prevent reversing)"""
        # Prevent 180-degree turns
        if (self.direction.value[0] * -1, self.direction.value[1] * -1) != new_direction.value:
            self.next_direction = new_direction
    
    def move(self):
        """Move snake in current direction"""
        self.direction = self.next_direction
        head_x, head_y = self.body[0]
        dx, dy = self.direction.value
        
        new_head = (head_x + dx, head_y + dy)
        self.body.appendleft(new_head)
        
        # Only remove tail if not growing
        if not self.should_grow:
            self.body.pop()
        else:
            self.should_grow = False
    
    def grow(self):
        """Mark snake to grow on next move"""
        self.should_grow = True
    
    def get_head(self):
        """Get snake's head position"""
        return self.body[0]
    
    def check_collision_with_self(self):
        """Check if snake collided with itself"""
        head = self.get_head()
        return head in list(self.body)[1:]
    
    def check_collision_with_walls(self):
        """Check if snake collided with walls"""
        head_x, head_y = self.get_head()
        return head_x < 0 or head_x >= GRID_WIDTH or head_y < 0 or head_y >= GRID_HEIGHT
    
    def draw(self, screen):
        """Draw snake on screen"""
        for i, (x, y) in enumerate(self.body):
            if i == 0:  # Draw head in bright green
                pygame.draw.rect(screen, GREEN, (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE))
            else:  # Draw body in darker green
                pygame.draw.rect(screen, (0, 200, 0), (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BLACK, (x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE), 1)

class Game:
    """Main game class"""
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)
        self.medium_font = pygame.font.Font(None, 48)
        
        self.show_start_menu = True
        self.reset_game()
    
    def reset_game(self):
        """Reset game state"""
        self.snake = Snake()
        self.food = Food(self.snake)
        self.score = 0
        self.game_over = False
    
    def pause_game(self):
        """Pause current game state"""
        self.paused_snake = self.snake
        self.paused_food = self.food
        self.paused_score = self.score
    
    def handle_events(self):
        """Handle user input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                # Start menu events
                if self.show_start_menu:
                    if event.key == pygame.K_n:  # New game
                        self.reset_game()
                        self.show_start_menu = False
                    elif event.key == pygame.K_r:  # Resume game
                        if hasattr(self, 'paused_snake'):
                            self.snake = self.paused_snake
                            self.food = self.paused_food
                            self.score = self.paused_score
                            self.show_start_menu = False
                        else:
                            # No saved game, start new
                            self.reset_game()
                            self.show_start_menu = False
                else:
                    # In-game events
                    if event.key == pygame.K_UP:
                        self.snake.change_direction(Direction.UP)
                    elif event.key == pygame.K_DOWN:
                        self.snake.change_direction(Direction.DOWN)
                    elif event.key == pygame.K_LEFT:
                        self.snake.change_direction(Direction.LEFT)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.change_direction(Direction.RIGHT)
                    elif event.key == pygame.K_SPACE and self.game_over:
                        self.show_start_menu = True
                    elif event.key == pygame.K_ESCAPE:
                        return False
        
        return True
    
    def update(self):
        """Update game state"""
        if self.show_start_menu or self.game_over:
            return
        
        self.snake.move()
        
        # Check food collision - snake grows
        if self.snake.get_head() == self.food.position:
            self.score += 10
            self.snake.grow()  # Mark snake to grow
            self.food.respawn()
        
        # Check collisions - ONLY die if hitting wall or self
        if self.snake.check_collision_with_walls() or self.snake.check_collision_with_self():
            self.game_over = True
            self.pause_game()  # Save game state
    
    def draw(self):
        """Draw everything on screen"""
        self.screen.fill(BLACK)
        
        # Draw start menu
        if self.show_start_menu:
            self.draw_start_menu()
        else:
            # Draw grid (optional, for better visibility)
            for x in range(0, WINDOW_WIDTH, GRID_SIZE):
                pygame.draw.line(self.screen, GRAY, (x, 0), (x, WINDOW_HEIGHT), 1)
            for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
                pygame.draw.line(self.screen, GRAY, (0, y), (WINDOW_WIDTH, y), 1)
            
            # Draw game objects
            self.food.draw(self.screen)
            self.snake.draw(self.screen)
            
            # Draw score
            score_text = self.font.render(f"Score: {self.score}", True, WHITE)
            self.screen.blit(score_text, (10, 10))
            
            # Draw game over screen
            if self.game_over:
                self.draw_game_over_screen()
        
        pygame.display.flip()
    
    def draw_game_over_screen(self):
        """Draw game over overlay"""
        # Semi-transparent overlay
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Game over text
        game_over_text = self.large_font.render("GAME OVER", True, RED)
        score_text = self.font.render(f"Final Score: {self.score}", True, YELLOW)
        restart_text = self.font.render("Press SPACE to continue", True, WHITE)
        
        game_over_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 60))
        score_rect = score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
        restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 60))
        
        self.screen.blit(game_over_text, game_over_rect)
        self.screen.blit(score_text, score_rect)
        self.screen.blit(restart_text, restart_rect)
    
    def draw_start_menu(self):
        """Draw start menu screen"""
        # Menu title
        title_text = self.large_font.render("SNAKE GAME", True, GREEN)
        title_rect = title_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 120))
        self.screen.blit(title_text, title_rect)
        
        # Check if there's a saved game
        has_saved_game = hasattr(self, 'paused_snake')
        
        # New Game option
        new_game_text = self.medium_font.render("N - New Game", True, YELLOW)
        new_game_rect = new_game_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 20))
        self.screen.blit(new_game_text, new_game_rect)
        
        # Resume Game option (if available)
        if has_saved_game:
            resume_text = self.medium_font.render(f"R - Resume Game (Score: {self.paused_score})", True, GREEN)
        else:
            resume_text = self.medium_font.render("R - Resume Game (No saved game)", True, GRAY)
        resume_rect = resume_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 40))
        self.screen.blit(resume_text, resume_rect)
        
        # Instructions
        instructions = self.font.render("Use Arrow Keys to Move | ESC to Quit", True, WHITE)
        instructions_rect = instructions.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT - 60))
        self.screen.blit(instructions, instructions_rect)
    
    def run(self):
        """Main game loop"""
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

def main():
    """Main entry point"""
    game = Game()
    game.run()

if __name__ == "__main__":
    main()

import pygame
import random
import math

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('🐦 Flappy Bird for Kids! 🐦')

# Colors - Kid-friendly pastels
SKY_BLUE = (135, 206, 235)
CLOUD_WHITE = (255, 255, 255)
BIRD_YELLOW = (255, 215, 0)
BIRD_ORANGE = (255, 165, 0)
PIPE_GREEN = (34, 139, 34)
PIPE_DARK = (0, 100, 0)
GROUND_BROWN = (139, 69, 19)
GRASS_GREEN = (124, 252, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SOFT_PINK = (255, 182, 193)
GOLD = (255, 215, 0)

# Game settings
GRAVITY = 0.5
JUMP_STRENGTH = -8
PIPE_WIDTH = 80
PIPE_GAP = 180
PIPE_SPEED = 3
GROUND_HEIGHT = 100

# Fonts
font = pygame.font.SysFont('Comic Sans MS', 24, bold=True)
big_font = pygame.font.SysFont('Comic Sans MS', 48, bold=True)
small_font = pygame.font.SysFont('Comic Sans MS', 18, bold=True)

class Bird:
    def __init__(self):
        self.x = WIDTH // 4
        self.y = HEIGHT // 2
        self.velocity = 0
        self.size = 25
        self.wing_angle = 0

    def jump(self):
        self.velocity = JUMP_STRENGTH

    def update(self):
        self.velocity += GRAVITY
        self.y += self.velocity
        self.wing_angle += 15  # For wing flapping animation

    def draw(self, screen):
        # Bird body (circle)
        pygame.draw.circle(screen, BIRD_YELLOW, (int(self.x), int(self.y)), self.size)
        pygame.draw.circle(screen, BIRD_ORANGE, (int(self.x), int(self.y)), self.size - 3)

        # Wing animation
        wing_offset = math.sin(math.radians(self.wing_angle)) * 5
        wing_y = self.y - 8 + wing_offset
        pygame.draw.ellipse(screen, BIRD_ORANGE,
                          (self.x - 15, wing_y - 8, 20, 16))

        # Eye
        eye_x, eye_y = self.x + 8, self.y - 5
        pygame.draw.circle(screen, WHITE, (int(eye_x), int(eye_y)), 6)
        pygame.draw.circle(screen, BLACK, (int(eye_x + 2), int(eye_y)), 3)
        pygame.draw.circle(screen, WHITE, (int(eye_x + 3), int(eye_y - 1)), 1)

        # Beak
        beak_points = [(self.x + self.size - 5, self.y),
                      (self.x + self.size + 10, self.y + 3),
                      (self.x + self.size - 5, self.y + 6)]
        pygame.draw.polygon(screen, BIRD_ORANGE, beak_points)

    def get_rect(self):
        return pygame.Rect(self.x - self.size, self.y - self.size,
                          self.size * 2, self.size * 2)

class Pipe:
    def __init__(self, x):
        self.x = x
        self.height = random.randint(150, HEIGHT - PIPE_GAP - GROUND_HEIGHT - 150)
        self.passed = False

    def update(self):
        self.x -= PIPE_SPEED

    def draw(self, screen):
        # Top pipe
        top_rect = pygame.Rect(self.x, 0, PIPE_WIDTH, self.height)
        pygame.draw.rect(screen, PIPE_GREEN, top_rect)
        pygame.draw.rect(screen, PIPE_DARK, top_rect, 3)

        # Top pipe cap
        cap_rect = pygame.Rect(self.x - 5, self.height - 20, PIPE_WIDTH + 10, 30)
        pygame.draw.rect(screen, PIPE_GREEN, cap_rect)
        pygame.draw.rect(screen, PIPE_DARK, cap_rect, 3)

        # Bottom pipe
        bottom_y = self.height + PIPE_GAP
        bottom_rect = pygame.Rect(self.x, bottom_y, PIPE_WIDTH, HEIGHT - bottom_y - GROUND_HEIGHT)
        pygame.draw.rect(screen, PIPE_GREEN, bottom_rect)
        pygame.draw.rect(screen, PIPE_DARK, bottom_rect, 3)

        # Bottom pipe cap
        cap_rect = pygame.Rect(self.x - 5, bottom_y, PIPE_WIDTH + 10, 30)
        pygame.draw.rect(screen, PIPE_GREEN, cap_rect)
        pygame.draw.rect(screen, PIPE_DARK, cap_rect, 3)

    def get_rects(self):
        top_rect = pygame.Rect(self.x, 0, PIPE_WIDTH, self.height)
        bottom_rect = pygame.Rect(self.x, self.height + PIPE_GAP, PIPE_WIDTH,
                                HEIGHT - self.height - PIPE_GAP - GROUND_HEIGHT)
        return [top_rect, bottom_rect]

    def is_off_screen(self):
        return self.x + PIPE_WIDTH < 0

def draw_background(screen):
    # Sky gradient
    for y in range(HEIGHT - GROUND_HEIGHT):
        color_ratio = y / (HEIGHT - GROUND_HEIGHT)
        r = int(135 + (255 - 135) * color_ratio * 0.3)
        g = int(206 + (255 - 206) * color_ratio * 0.3)
        b = int(235 + (255 - 235) * color_ratio * 0.1)
        pygame.draw.line(screen, (r, g, b), (0, y), (WIDTH, y))

    # Clouds
    cloud_positions = [(100, 100), (300, 150), (500, 80), (150, 200), (450, 180)]
    for x, y in cloud_positions:
        draw_cloud(screen, x, y)

    # Ground
    ground_rect = pygame.Rect(0, HEIGHT - GROUND_HEIGHT, WIDTH, GROUND_HEIGHT)
    pygame.draw.rect(screen, GROUND_BROWN, ground_rect)

    # Grass on ground
    grass_rect = pygame.Rect(0, HEIGHT - GROUND_HEIGHT, WIDTH, 20)
    pygame.draw.rect(screen, GRASS_GREEN, grass_rect)

def draw_cloud(screen, x, y):
    # Simple cloud made of circles
    pygame.draw.circle(screen, CLOUD_WHITE, (x, y), 20)
    pygame.draw.circle(screen, CLOUD_WHITE, (x + 25, y), 25)
    pygame.draw.circle(screen, CLOUD_WHITE, (x + 50, y), 20)
    pygame.draw.circle(screen, CLOUD_WHITE, (x + 25, y - 15), 20)

def draw_score(screen, score):
    score_text = big_font.render(str(score), True, WHITE)
    score_outline = big_font.render(str(score), True, BLACK)

    # Draw outline
    for dx in [-2, -1, 0, 1, 2]:
        for dy in [-2, -1, 0, 1, 2]:
            if dx != 0 or dy != 0:
                screen.blit(score_outline, (WIDTH//2 - score_outline.get_width()//2 + dx, 50 + dy))

    # Draw main text
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, 50))

def draw_game_over(screen, score, high_score):
    # Semi-transparent overlay
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(128)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))

    # Game Over text
    game_over_text = big_font.render('Game Over!', True, WHITE)
    screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//2 - 100))

    # Score
    score_text = font.render(f'Score: {score}', True, WHITE)
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2 - 50))

    # High Score
    if score == high_score and score > 0:
        new_record_text = font.render('🎉 NEW RECORD! 🎉', True, GOLD)
        screen.blit(new_record_text, (WIDTH//2 - new_record_text.get_width()//2, HEIGHT//2 - 20))
    else:
        high_score_text = font.render(f'Best: {high_score}', True, WHITE)
        screen.blit(high_score_text, (WIDTH//2 - high_score_text.get_width()//2, HEIGHT//2 - 20))

    # Instructions
    restart_text = font.render('Press SPACE to play again', True, WHITE)
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 20))

    quit_text = small_font.render('Press ESC to quit', True, WHITE)
    screen.blit(quit_text, (WIDTH//2 - quit_text.get_width()//2, HEIGHT//2 + 60))

def draw_start_screen(screen):
    draw_background(screen)

    # Title
    title_text = big_font.render('🐦 Flappy Bird 🐦', True, WHITE)
    title_outline = big_font.render('🐦 Flappy Bird 🐦', True, BLACK)

    # Draw outline
    for dx in [-2, -1, 0, 1, 2]:
        for dy in [-2, -1, 0, 1, 2]:
            if dx != 0 or dy != 0:
                screen.blit(title_outline, (WIDTH//2 - title_outline.get_width()//2 + dx, HEIGHT//2 - 150 + dy))

    screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, HEIGHT//2 - 150))

    # Instructions
    instructions = [
        'Press SPACE or click to flap!',
        'Avoid the pipes!',
        'Collect points by passing through!',
        '',
        'Press SPACE to start!'
    ]

    for i, instruction in enumerate(instructions):
        color = WHITE if instruction != 'Press SPACE to start!' else SOFT_PINK
        text = font.render(instruction, True, color)
        screen.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 - 50 + i * 30))

def main():
    clock = pygame.time.Clock()
    bird = Bird()
    pipes = []

    # Game state
    game_state = 'start'  # 'start', 'playing', 'game_over'
    score = 0
    high_score = 0

    # Pipe spawning
    pipe_spawn_timer = 0
    pipe_spawn_delay = 90  # frames

    running = True
    while running:
        dt = clock.tick(60)

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if game_state == 'start':
                        game_state = 'playing'
                        bird = Bird()
                        pipes = []
                        score = 0
                        pipe_spawn_timer = 0
                    elif game_state == 'playing':
                        bird.jump()
                    elif game_state == 'game_over':
                        game_state = 'start'
                elif event.key == pygame.K_ESCAPE:
                    running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    if game_state == 'start':
                        game_state = 'playing'
                        bird = Bird()
                        pipes = []
                        score = 0
                        pipe_spawn_timer = 0
                    elif game_state == 'playing':
                        bird.jump()

        # Game logic
        if game_state == 'playing':
            # Update bird
            bird.update()

            # Spawn pipes
            pipe_spawn_timer += 1
            if pipe_spawn_timer >= pipe_spawn_delay:
                pipes.append(Pipe(WIDTH))
                pipe_spawn_timer = 0

            # Update pipes
            for pipe in pipes[:]:
                pipe.update()
                if pipe.is_off_screen():
                    pipes.remove(pipe)
                # Check for scoring
                if not pipe.passed and pipe.x + PIPE_WIDTH < bird.x:
                    pipe.passed = True
                    score += 1

            # Check collisions
            bird_rect = bird.get_rect()

            # Ground collision
            if bird.y + bird.size >= HEIGHT - GROUND_HEIGHT:
                game_state = 'game_over'
                high_score = max(high_score, score)

            # Ceiling collision
            if bird.y - bird.size <= 0:
                game_state = 'game_over'
                high_score = max(high_score, score)

            # Pipe collision
            for pipe in pipes:
                pipe_rects = pipe.get_rects()
                for pipe_rect in pipe_rects:
                    if bird_rect.colliderect(pipe_rect):
                        game_state = 'game_over'
                        high_score = max(high_score, score)

        # Draw everything
        if game_state == 'start':
            draw_start_screen(screen)
        else:
            draw_background(screen)

            # Draw pipes
            for pipe in pipes:
                pipe.draw(screen)

            # Draw bird
            bird.draw(screen)

            # Draw score
            if game_state == 'playing':
                draw_score(screen, score)

            # Draw game over screen
            if game_state == 'game_over':
                draw_game_over(screen, score, high_score)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
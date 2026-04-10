import pygame

pygame.init()

WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("My first game screen")

BACKGROUND_COLOR = (0, 0, 0) 
RECT_COLOR = (0, 150, 255)   
TEXT_COLOR = (255, 255, 255) 

font = pygame.font.SysFont("Arial", 36)
text_surface = font.render("Hello, Pygame!", True, TEXT_COLOR)
text_rect = text_surface.get_rect(center=(WIDTH // 2, 100))

rect_width, rect_height = 200, 150
rect_x = (WIDTH - rect_width) // 2
rect_y = (HEIGHT - rect_height) // 2
my_rect = pygame.Rect(rect_x, rect_y, rect_width, rect_height)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BACKGROUND_COLOR)
    pygame.draw.rect(screen, RECT_COLOR, my_rect)
    screen.blit(text_surface, text_rect)
    pygame.display.flip()

pygame.quit()
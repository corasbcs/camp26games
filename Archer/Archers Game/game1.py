import pygame
import asyncio
import random
import sys
 
WIDTH = 1000
HEIGHT = 600
 
async def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Gem Catcher")
    clock = pygame.time.Clock()
 
    # Load images
    background = pygame.image.load("bckground.png").convert()
    ship_img = pygame.image.load("playership1_blue.png").convert_alpha()
    gem_img = pygame.image.load("gemred.png").convert_alpha()
 
    # Set up rects
    ship_rect = ship_img.get_rect()
    ship_rect.x = 370
    ship_rect.y = 550
 
    gem_rect = gem_img.get_rect()
    gem_rect.x = random.randint(20, 780)
    gem_rect.y = 0
 
    # Fonts
    font_large = pygame.font.SysFont(None, 60)
    font_med = pygame.font.SysFont(None, 45)
    font_small = pygame.font.SysFont(None, 35)
 
    # Game state
    score = 0
    lives = 3
    game_over = False
 
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
 
        if not game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                ship_rect.x -= 8
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                ship_rect.x += 8
 
            # Gem falls faster as score increases
            gem_rect.y += int(3 + score / 5)
 
            # Catch gem
            if gem_rect.colliderect(ship_rect):
                gem_rect.x = random.randint(20, 780)
                gem_rect.y = 0
                score += 1
 
            # Gem missed
            if gem_rect.y > HEIGHT:
                lives -= 1
                gem_rect.x = random.randint(20, 780)
                gem_rect.y = 0
                if lives == 0:
                    game_over = True
 
        # Draw
        screen.blit(background, (0, 0))
 
        if game_over:
            msg = font_large.render("Game Over, eggman.", True, (255, 255, 255))
            score_msg = font_small.render("Score: " + str(score), True, (255, 255, 255))
            screen.blit(msg, (360, 300))
            screen.blit(score_msg, (360, 350))
        else:
            screen.blit(ship_img, ship_rect)
            screen.blit(gem_img, gem_rect)
            score_text = font_med.render("Score: " + str(score), True, (255, 255, 255))
            screen.blit(score_text, (15, 10))
            if lives == 3:
                lives_color = (255, 255, 255)
            elif lives == 2:
                lives_color = (255, 255, 0)
            else:
                lives_color = (255, 0, 0)
            lives_text = font_med.render("Lives: " + str(lives), True, lives_color)
            screen.blit(lives_text, (15, 50))
 
        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)  # required for Pygbag
 
asyncio.run(main())
 

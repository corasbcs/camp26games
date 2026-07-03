import pygame
import asyncio
import random
import sys

WIDTH = 800
HEIGHT = 600

async def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Gem Catcher")
    clock = pygame.time.Clock()

    # Load images
    ship_img = pygame.image.load("images/fishpink_swim.png").convert_alpha()
    gem_img = pygame.image.load("images/star.png").convert_alpha()

    # Set up rects
    ship_rect = ship_img.get_rect()
    ship_rect.x = 370
    ship_rect.y = 550

    gem_rect = gem_img.get_rect()
    gem_rect.x = random.randint(20, 780)
    gem_rect.y = 0

    # Fonts
    font_large = pygame.font.SysFont(None, 60)
    font_small = pygame.font.SysFont(None, 30)

    # Game state
    score = 0
    lives = 3
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEMOTION:
                ship_rect.x = event.pos[0]

        if not game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                ship_rect.x -= 5
            if keys[pygame.K_RIGHT]:
                ship_rect.x += 5

            gem_rect.y += int(4 + score / 5)

            if gem_rect.y > HEIGHT:
                lives -= 1
                gem_rect.x = random.randint(20, 780)
                gem_rect.y = 0
                if lives == 0:
                    game_over = True

            if gem_rect.colliderect(ship_rect):
                score += 1
                gem_rect.x = random.randint(20, 780)
                gem_rect.y = 0

        # Draw
        screen.fill((242, 238, 226))

        if game_over:
            msg = font_large.render("Game Over", True, (97, 39, 24))
            score_msg = font_large.render("Score: " + str(score), True, (97, 39, 24))
            screen.blit(msg, (360, 300))
            screen.blit(score_msg, (360, 350))
        else:
            screen.blit(gem_img, gem_rect)
            screen.blit(ship_img, ship_rect)
            score_text = font_small.render("Score: " + str(score), True, (97, 39, 24))
            screen.blit(score_text, (15, 10))
            lives_text = font_small.render("Lives: " + str(lives), True, (97, 39, 24))
            screen.blit(lives_text, (15, 30))

        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)

asyncio.run(main())

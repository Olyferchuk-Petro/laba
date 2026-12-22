import pygame


def run():
    player = pygame.Rect(0, 0, 20, 20)
    coin = pygame.Rect(10, 10, 5, 5)
    return player.colliderect(coin)

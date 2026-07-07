import os
import pygame

WIDTH, HEIGHT = 600, 600
ROWS, COLUMNS = 8, 8
SQUARE_SIZE = WIDTH // COLUMNS

BLACK, BLACK_BORDER = (11, 83, 69), (28, 40, 51)
WHITE, WHITE_BORDER = (255, 255, 255), (39, 55, 70)
LIGHT_BROWN, DARK_BROWN = (208, 236, 231), (82, 190, 128)
GREY = (30, 132, 73)

# Putanje se računaju u odnosu na lokaciju ovog fajla, a ne u odnosu na
# direktorijum iz kog se pokreće skripta (rešava "FileNotFoundError" kad se
# main.py pokrene iz drugog foldera, npr. iz IDE-a ili preko drugog terminala).
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "../images")

WHITE_CROWN = pygame.transform.scale(
    pygame.image.load(os.path.join(IMAGES_DIR, "white_crown.png")), (40, 40))
BLACK_CROWN = pygame.transform.scale(
    pygame.image.load(os.path.join(IMAGES_DIR, "black_crown.png")), (40, 40))

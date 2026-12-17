import pygame
import os
from minesweeper import SpriteSheet

pygame.display.init()
pygame.mixer.init()
explode_sfx = pygame.mixer.Sound(os.path.join("audio", "lose.mp3"))
tick_sfx = pygame.mixer.Sound(os.path.join("audio", "tick.mp3"))
explode_sfx.set_volume(0.25)
tick_sfx.set_volume(0.1)

display_info = pygame.display.Info()

screen_width, screen_height = 900, 900
temp_width, temp_height = 900, 900
FULL_W, FULL_H = display_info.current_w, display_info.current_h

# =============== VARIABLES REGARDING EVERYTHING =============== #
# screen_width, screen_height = FULL_W, FULL_H
gamestate = "Menu"
running = True
end_game = win = timer_active = False

fading_value = 255
fading_time = 15

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (50, 50, 50)
LIGHTGRAY = (100, 100, 100)

# =============== WINDOW =============== #
icon = pygame.image.load(os.path.join("assets", "icon.png"))
# WINDOW = pygame.window.Window(title="Minesweeper", fullscreen_desktop=True)
WINDOW = pygame.window.Window(title="Minesweeper", fullscreen_desktop=False, size=(screen_width, screen_height))
WINDOW.set_icon(icon)
screen = WINDOW.get_surface()
initiate_center = None

black_fading = pygame.Surface((FULL_W, FULL_H))
black_fading.fill(BLACK)

# =============== FUNCTIONS =============== #
def drawrect(color, rect):
    return pygame.draw.rect(screen, color, rect, 0)

def loadimg(folder, image):
    return pygame.image.load(os.path.join(folder, image)).convert_alpha()

def drawblit(text, location):
    return screen.blit(text, location)

# =============== BUTTONS, TEXT, & IMAGES =============== #
tile_sheet_image = loadimg("assets", "tile_sheet.png")
number_sheet_image = loadimg("assets", "number_sheet.png")
face_sheet_image = loadimg("assets", "face_sheet.png")

tile_sheet = SpriteSheet(tile_sheet_image)
number_sheet = SpriteSheet(number_sheet_image)
face_sheet = SpriteSheet(face_sheet_image)

default_information = ["***** - PLAYER PREFERENCES - *****", "\nFullscreen: False", "\nAspectRatio: 900x900", "\nWindowIndex: 0", "\nSoundSlider: 50%",
                    "\nNumTiles: 16x16", "\nNumMines: 40", "\nFirst-ClickSafety: False", "\nScoreStreak: True",
                    "\nFaceSkin: Classic", "\nTileSkin: Classic", "\nBGColor: (50, 50, 50)", "\n** - STATS - **",
                    "\nWinsThisSession: 0", "\nWinsEver: 0", "\nLossesThisSession: 0", "\nLossesEver: 0", "\nAverageTime: 0:00",
                    "\nFastestTime: 0:00", "\nMostPlayedPreset: None"]

window_sizes = ["900x900", "1024x768", "1280x720", "1280x800", "1440x900", "1600x1200", "1680x1050", "1920x1080", "2560x1440", "2560x1600"]
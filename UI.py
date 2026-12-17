import pygame
from settings import initiate_center, screen, tile_sheet, WHITE, BLACK, window_sizes, WINDOW, temp_width, temp_height, screen_width, screen_height
from minesweeper import tile_scale

pygame.display.init()
pygame.font.init()

# classes
class Button:
   def __init__(self, x, y, width, height, text, font_size, font_color, bgcolor, interactable):
      self.width, self.height, self.font_color, self.base_text, self.bgcolor, self.interactable = width, height, font_color, text, bgcolor, interactable
      font = pygame.font.SysFont("Times New Roman", font_size)
      self.text = font.render(text, True, font_color)

      centerpos = screen.get_rect().center
      centerx, centery = centerpos
      if x == y == None:
         location = self.rect.get_rect(center=(centerx, centery))
      elif isinstance(x, int) and y == None:
         location = (x, centery)
      elif x == None and isinstance(y, int):
         location = (centerx - 45, centery + y)
      else:
         location = (x, y)

      localx, localy = location
      self.location = location
      self.rect = pygame.Rect((localx, localy, width, height))
      self.textlocation = self.text.get_rect(center=self.rect.center)

class OUTLINEBUTTON:
   def __init__(self, x, y, width, height, bgcolor):
      self.bgcolor = bgcolor

      centerpos = screen.get_rect().center
      centerx, centery = centerpos
      if x == y == None:
         location = self.rect.get_rect(center=(centerx, centery))
      elif isinstance(x, int) and y == None:
         location = (x, centery)
      elif x == None and isinstance(y, int):
         location = (centerx - 50, centery + y)
      else:
         location = (x, y)

      localx, localy = location
      self.rect = pygame.Rect((localx, localy, width, height))

class Text:
   def __init__(self, text, font_size, x, y, color, base_text):
      font = pygame.font.SysFont("Times New Roman", font_size)
      self.text = font.render(text, True, color)
      self.y = y
      self.base_text = base_text
      if x == y == initiate_center:
         centerpos = screen.get_rect().center
         centerx, centery = centerpos
         self.textlocation = self.text.get_rect(center=(centerx, centery))
      else:
         self.textlocation = (x, y)

class Checkbox:
   def __init__(self, name, x, y, frame, scale, toggle):
      self.name, self.location, self.interactable = name, (x, y), False
      self.rect = pygame.Rect((x, y, 16 * scale, 16 * scale))
      self.image = tile_sheet.get_image(frame, 16, 16, scale)
      self.toggle = toggle

class DropDown:
   def __init__(self, name, x, y, list):
      self.name, self.location, self.interactable, self.list = name, (x, y), False, list
      self.rect = pygame.Rect((x, y, 100, 50))

class ArrowTile:
   def __init__(self, x, y, scale, direction):
      self.interactable = True
      self.rect = pygame.Rect((x, y, 16 * scale, 16 * scale))
      self.location = (x, y)
      self.direction = direction
      self.temp_img = None
      if direction == "Left":
         self.image = tile_sheet.get_image(18, 16, 16, scale)
         self.pressed = tile_sheet.get_image(20, 16, 16, scale)
      elif direction == "Right":
         self.image = tile_sheet.get_image(19, 16, 16, scale)
         self.pressed = tile_sheet.get_image(21, 16, 16, scale)


def fontrendering(text, font_size, color):
  font = pygame.font.SysFont("Times New Roman", font_size)
  return font.render(text, True, color)

# ============================== Reloading UI ============================== #
scale = (tile_scale - 0.5)
aspectratio_size = Text(text="  ###x###", font_size=18, x=220, y=276, color=WHITE, base_text="  ###x###")
def Menu():
    header_text = Text(text="Test", font_size=60, x=initiate_center, y=initiate_center, color=WHITE, base_text="")
    
    credits = Text("made by /jm\\", 15, 10, 20, WHITE, "")
    outline_start_button = OUTLINEBUTTON(None, 75, 110, 60, WHITE)
    outline_settings_button = OUTLINEBUTTON(None, 150, 110, 60, WHITE)
    outline_quit_button = OUTLINEBUTTON(None, 225, 110, 60, WHITE)

    start_button = Button(x=None, y=80, width=100, height=50, text="Start", font_size=20, font_color=WHITE, bgcolor=BLACK, interactable=False)
    settings_button = Button(None, 155, 100, 50, "Settings", 20, WHITE, BLACK, False)
    quit_button = Button(None, 230, 100, 50, "Quit", 20, WHITE, BLACK, False)
    back_button = Button(35, 20, 75, 50, "\N{LEFTWARDS ARROW} Back", 20, WHITE, BLACK, False)

    buttons = [start_button, settings_button, back_button, quit_button]
    return header_text, start_button, outline_start_button, settings_button, outline_settings_button, back_button, quit_button, outline_quit_button, buttons, credits, buttons

def Settings(FS_CB):
    fullscreen_checkbox = Checkbox(name="Fullscreen", x=200, y=190, frame=0, scale=scale, toggle=FS_CB)
    video_and_audio_header = Text(text="~ Video & Audio ~", font_size=23, x=80, y=160, color=WHITE, base_text="")
    fullscreen_text = Text("Fullscreen?", 20, 65, 200, WHITE, "")
    aspectratio_text = Text("Aspect Ratio:", 20, 65, 275, WHITE, "Aspect Ratio:")
    aspectratio_left_button = ArrowTile(x=190, y=275, scale=scale / 1.5, direction="Left")
    aspectratio_right_button = ArrowTile(x=310, y=275, scale=scale / 1.5, direction="Right")

    gameplay_header = Text(text="~ Gameplay ~", font_size=23, x=385, y=160, color=WHITE, base_text="")
    num_of_tiles_text = Text("Tile Amount: ", 20, 370, 200, WHITE, "")


    checkboxes = [fullscreen_checkbox]
    arrowtiles = [aspectratio_left_button, aspectratio_right_button]
    return video_and_audio_header, fullscreen_text, aspectratio_text, aspectratio_left_button, aspectratio_right_button, gameplay_header, num_of_tiles_text, checkboxes, arrowtiles

def Change_Settings(selected_setting, boolean, frameorindex):
   global fullscreen_checkbox, aspectratio_size, temp_width, temp_height, screen_width, screen_height
   match selected_setting:
      case "Fullscreen":
         fullscreen_checkbox = Checkbox(name="Fullscreen", x=200, y=190, frame=frameorindex, scale=scale, toggle=boolean)
      case "Aspect Ratio":
         if isinstance(frameorindex, int): # default
               screen_width, screen_height = int(window_sizes[frameorindex][:3]), int(window_sizes[frameorindex][4:6])
         else:
               width_displacement = height_displacement = None
               temp = frameorindex.replace(" ", "")
               if len(temp) - 1 == 7: # 3num x 3num
                  width_displacement, height_displacement = 3, 4
               else: # 4num x 3num / 4num
                  width_displacement, height_displacement = 4, 5

               screen_width = temp_width = int(temp[:width_displacement])
               screen_height = temp_height = int(temp[height_displacement:])
               aspectratio_size.text = fontrendering(temp, 18, WHITE)
               WINDOW.size = (screen_width, screen_height)
               WINDOW.position = pygame.WINDOWPOS_CENTERED
      case _:
         pass

   return screen_width, screen_height
import pygame, os
import UI, minesweeper, configurating, pygame_widgets
from settings import *
from LOOP import *
from pygame_widgets.dropdown import Dropdown

pygame.display.init()
pygame.font.init()
clock = pygame.time.Clock()

header_text, start_button, outline_start_button, settings_button, outline_settings_button, back_button, quit_button, outline_quit_button, buttons, credits, buttons = UI.Menu()

def Start():
    global face, timer_num_img, timer_num_local, mine_num_img, mine_num_local, gamestate
    face = minesweeper.Face(face_sheet, screen_width, screen_height, False)
    timer_num_img, timer_num_local = minesweeper.minesweeper_timer(number_sheet, screen_width, screen_height)
    mine_num_img, mine_num_local = minesweeper.remaining_mines(number_sheet, screen_width, screen_height)
    gamestate = "Start"
    start_button.interactable = settings_button.interactable = False
    face.interactable = True
    configurating.make_tiles(minesweeper.num_rows, minesweeper.num_columns, tile_sheet, minesweeper.tile_scale, screen_width, screen_height, minesweeper.Tile, minesweeper.tiles, minesweeper.sweeper_map, minesweeper.sweeper_map_location, minesweeper.mines)
    
    for tile in minesweeper.tiles:
        tile.interactable = True

preference_data = None
try: # if have opened prior
    if os.path.isfile("info.txt"):
        pass

    with open("info.txt", "r") as f:
        preference_data = f.readlines()

    # == fullscreen
    FS_bool = eval(preference_data[1][12:])
    frame = 17 if FS_bool else 16
    screen_width, screen_height = UI.Change_Settings("Fullscreen", FS_bool, frame)

    # == aspect ratio
    match int(preference_data[3][13]):
        case 0:
            aspect_text = "  " + preference_data[2][13:]
        case 1 | 2 | 3 | 4:
            aspect_text = " " + preference_data[2][13:]
        case _:
            aspect_text = preference_data[2][13:]
    screen_width, screen_height = UI.Change_Settings("Aspect Ratio", None, aspect_text)
    temp_width, temp_height = screen_width, screen_height

    video_and_audio_header, fullscreen_text, aspectratio_text, aspectratio_left_button, aspectratio_right_button, gameplay_header, num_of_tiles_text, checkboxes, arrowtiles = UI.Settings(FS_bool)

except FileNotFoundError:
    with open("info.txt", "w") as f:
        for text in default_information:
            f.write(text)

    with open("info.txt", "r") as f:
        preference_data = f.readlines()

    # == fullscreen
    frame = 17 if eval(preference_data[1][12:]) else 16
    screen_width, screen_height = UI.Change_Settings("Fullscreen", False, frame)
    # == aspect ratio
    screen_width, screen_height = UI.Change_Settings("Aspect Ratio", None, 0)

    temp_width, temp_height = screen_width, screen_height
    video_and_audio_header, fullscreen_text, aspectratio_text, aspectratio_left_button, aspectratio_right_button, gameplay_header, num_of_tiles_text, checkboxes, arrowtiles = UI.Settings(False)

# =============== RUNNING =============== #
while running:
    print("actual:", screen_width, screen_height)
    print("temp:", temp_width, temp_height)
    screen.fill(GRAY)
    mouse_pos = pygame.mouse.get_pos()
    clickable_mouse = False
    window_offscreen()
    TICKING_TIMER(timer_active)

    header_text, start_button, outline_start_button, settings_button, outline_settings_button, back_button, quit_button, outline_quit_button, buttons, credits, buttons = UI.Menu()

    # =============== SETTINGS LOGIC =============== #
    for checkbox in checkboxes:
        match checkbox.name:
            case "Fullscreen":
                end_result = frame = None
                if checkbox.toggle:
                    if temp_width == screen_width:
                        temp_width, temp_height = screen_width, screen_height
                    screen_width, screen_height = FULL_W, FULL_H
                    WINDOW.set_fullscreen(True)
                    end_result = True
                    frame = 17
                elif not checkbox.toggle:
                    temp_width, temp_height = screen_width, screen_height
                    WINDOW.set_windowed()
                    end_result = False
                    frame = 16

                with open("info.txt", "a") as f:
                    if end_result:
                        preference_data[1] = "Fullscreen: True\n"
                    else:
                        preference_data[1] = "Fullscreen: False\n"

                with open("info.txt", "w") as f:
                    f.writelines(preference_data)

                screen_width, screen_height = UI.Change_Settings("Fullscreen", end_result, frame)

            case "AspectRatio":
                end_result = frame = None
                pass

    # =============== GAMESTATE =============== #
    match gamestate:
        case "Menu": # =============== MENU SCREEN =============== #
            for button in [outline_start_button, outline_settings_button, outline_quit_button, start_button, settings_button, quit_button]:
                drawrect(button.bgcolor, button.rect)

            for text in [header_text, credits, start_button, settings_button, quit_button]:
                drawblit(text.text, text.textlocation)

            for checkbox in checkboxes:
                checkbox.interactable = False

            if fading_value >= 0:
                fading_value -= fading_time
            elif fading_value <= 0:
                start_button.interactable = settings_button.interactable = quit_button.interactable = True

        case "Start": # =============== GAMEPLAY SCREEN =============== #
            # ===== UPDATE TIMERS ====
            timer_num_img = minesweeper.timer_display(timer_num_img, number_sheet, minesweeper.tile_scale)
            minesweeper.mines, mine_num_img = minesweeper.mines_display(minesweeper.mines, mine_num_img, number_sheet, minesweeper.tile_scale)

            # ===== SHOW ALL TILES =====
            for i in range(len(minesweeper.sweeper_map)):
                drawblit(minesweeper.sweeper_map[i], minesweeper.sweeper_map_location[i])

            for i in range(len(timer_num_img)):
                drawblit(timer_num_img[i], timer_num_local[i])
                drawblit(mine_num_img[i], mine_num_local[i])


            drawrect(BLACK, face.rect)
            drawrect(back_button.bgcolor, back_button.rect)
            drawblit(back_button.text, back_button.location)
            drawblit(face.img, (face.x, face.y))
            back_button.interactable = True

        case "Settings": # =============== SETTINGS SCREEN =============== #
            back_button.interactable = True

            for checkbox in checkboxes:
                checkbox.interactable = True

            for arrowtile in arrowtiles:
                if (arrowtile == aspectratio_left_button or arrowtile == aspectratio_right_button) and (screen_width == FULL_W and screen_height == FULL_H):
                    arrowtile.interactable = False
                    aspectratio_text.text = UI.fontrendering(str(aspectratio_text.base_text), 20, LIGHTGRAY)
                    UI.aspectratio_size.text = UI.fontrendering(str(UI.aspectratio_size.base_text), 20, LIGHTGRAY)
                else:
                    arrowtile.interactable = True
                    aspectratio_text.text = UI.fontrendering(str(aspectratio_text.base_text), 20, WHITE)
                    UI.aspectratio_size.text = UI.fontrendering(str(UI.aspectratio_size.base_text), 20, WHITE)

            drawrect(back_button.bgcolor, back_button.rect)

            for thing in [fullscreen_text, video_and_audio_header, aspectratio_text, back_button, UI.aspectratio_size, gameplay_header, num_of_tiles_text]:
                drawblit(thing.text, thing.textlocation)
                
            drawblit(UI.fullscreen_checkbox.image, UI.fullscreen_checkbox.location)
            drawblit(aspectratio_left_button.image, aspectratio_left_button.location)
            drawblit(aspectratio_right_button.image, aspectratio_right_button.location)
            drawrect(settings_button.bgcolor, settings_button.rect)
            drawblit(settings_button.text, settings_button.location)


        case "Quitting":
            if fading_value < 255:
                fading_value += fading_time
            elif fading_value == 255:
                running = False

    # ============================== EVENT HANDLER ============================== #
    events = pygame.event.get()
    for ev in events:
        MOUSEDOWN = (ev.type == pygame.MOUSEBUTTONDOWN)
        running = QUIT(ev)

        if MOUSEDOWN and ev.button == 1 and gamestate == "Start" and face.rect.collidepoint(mouse_pos) and face.interactable:
            end_game = win = timer_active = RESTARTING()

        # =============== BUTTON UI VISUALS =============== #
        for button in buttons:
            if button.rect.collidepoint(mouse_pos) and fading_value <= 0  and button.interactable:
                button.text = UI.fontrendering(button.base_text, 20, ("#b3b3ff"))
                clickable_mouse = True
            else:
                button.text = UI.fontrendering(button.base_text, 20, WHITE)

        for checkbox in checkboxes:
            if gamestate == "Settings" and checkbox.interactable:
                if MOUSEDOWN:
                    if ev.button == 1 and checkbox.rect.collidepoint(mouse_pos):
                        if not checkbox.toggle:
                            checkbox.image = tile_sheet.get_image(17, 16, 16, (minesweeper.tile_scale - 0.5))
                            checkbox.toggle = True
                        elif checkbox.toggle:
                            checkbox.image = tile_sheet.get_image(16, 16, 16, (minesweeper.tile_scale - 0.5))
                            checkbox.toggle = False

                elif checkbox.rect.collidepoint(mouse_pos):
                    clickable_mouse = True

        for arrowtile in arrowtiles:
            if arrowtile.rect.collidepoint(mouse_pos) and arrowtile.interactable:
                clickable_mouse = True
                if MOUSEDOWN and ev.button == 1:
                    arrowtile.temp_img = arrowtile.image
                    arrowtile.image = arrowtile.pressed

        # =============== TILE LOGIC =============== #
        if not end_game or win:
            for i, tile in enumerate(minesweeper.tiles):
                if MOUSEDOWN and ev.button == 1 and tile.rect.collidepoint(mouse_pos) and tile.interactable and not tile.flagged: # clicking on a non-flagged tile
                        tile.interactable = False
                        if tile.mine:
                            tile.revealed_img = tile_sheet.get_image(3, 16, 16, minesweeper.tile_scale)
                            minesweeper.sweeper_map[i] = tile.revealed_img
                            tile.revealed = True
                            end_game = True
                            explode_sfx.play()
                        else:
                            minesweeper.sweeper_map[i] = tile.revealed_img
                            tile.revealed = True
                            timer_active = True
                        if tile.empty:
                            configurating.reveal_tiles_around(minesweeper.tiles, i, minesweeper.num_columns, minesweeper.num_rows, minesweeper.sweeper_map)

                elif MOUSEDOWN and ev.button == 3 and tile.rect.collidepoint(mouse_pos) and tile.interactable: # right clicking on a tile
                    
                    if tile.flagged:
                        minesweeper.sweeper_map[i] = tile_sheet.get_image(0, 16, 16, minesweeper.tile_scale)
                        tile.flagged = False
                        minesweeper.mines += 1
                    else:
                        minesweeper.sweeper_map[i] = tile_sheet.get_image(1, 16, 16, minesweeper.tile_scale)
                        tile.flagged = True
                        minesweeper.mines -= 1
                
                elif tile.rect.collidepoint(mouse_pos) and tile.interactable: # hovering over any non-revealed tile
                    clickable_mouse = True

                if tile.revealed and tile.flagged: # if it's revealed and also flagged, unflag it
                    tile.flagged = False
                    minesweeper.mines += 1
        elif end_game:
            timer_active = False

        # =============== CHECK IF WON =============== #
        tally_revealed = 0
        for tile in minesweeper.tiles:
            if not end_game:
                if tile.revealed and not tile.mine:
                    tally_revealed += 1

                if tally_revealed == ((minesweeper.num_columns * minesweeper.num_rows) - minesweeper.total_mines):
                    win = True
                    timer_active = False
        # =============== FACE LOGIC =============== #
        if gamestate == "Start":
            if MOUSEDOWN and ev.button == 1 and face.rect.collidepoint(mouse_pos) and face.interactable: # pressing down face
                face.img = minesweeper.change_face(face, "clicked", face_sheet)

            elif win:
                face.img = minesweeper.change_face(face, "win", face_sheet)

                for tile in minesweeper.tiles:
                    tile.interactable = False
            
            elif end_game:
                face.img = minesweeper.change_face(face, "lost", face_sheet)
            elif not end_game:
                face.img = minesweeper.change_face(face, "smile", face_sheet)

            if face.rect.collidepoint(mouse_pos) and face.interactable: # hovering over face
                clickable_mouse = True

            # =============== UI BUTTON LOGIC =============== #
        if MOUSEDOWN:
            if ev.button == 1:
                if start_button.rect.collidepoint(mouse_pos) and start_button.interactable and gamestate == "Menu": # pressing start from menu
                    Start()

                elif settings_button.rect.collidepoint(mouse_pos) and settings_button.interactable and gamestate == "Menu": # pressing settings from menu
                    gamestate = "Settings"
                    start_button.interactable = False
                    settings_button.interactable = False

                if back_button.rect.collidepoint(mouse_pos) and back_button.interactable and gamestate == "Start": # going back to menu from start
                    gamestate = "Menu"
                    start_button.interactable = True
                    settings_button.interactable = True
                    face.interactable = False
                    
                    minesweeper.mines = minesweeper.total_mines
                    minesweeper.tiles = []
                    minesweeper.sweeper_map = []
                    minesweeper.sweeper_map_location = []
                    minesweeper.minesweeper_time = 0
                    end_game = win = timer_active = False

                    for tile in minesweeper.tiles:
                        tile.interactable = False

                elif back_button.rect.collidepoint(mouse_pos) and back_button.interactable and gamestate == "Settings": # going back to menu from settings
                    gamestate = "Menu"
                    start_button.interactable = True
                    settings_button.interactable = True

                if quit_button.rect.collidepoint(mouse_pos) and quit_button.interactable and gamestate == "Menu": # quitting
                    start_button.interactable = settings_button.interactable = quit_button.interactable = False
                    gamestate = "Quitting"

                # == SETTINGS ==
                if (aspectratio_right_button.rect.collidepoint(mouse_pos) and aspectratio_right_button.interactable) or (aspectratio_left_button.rect.collidepoint(mouse_pos) and aspectratio_left_button.interactable) and gamestate == "Settings":
                    screen_width, screen_height, temp_width, temp_height = choosing_aspect_ratio(aspectratio_right_button, mouse_pos, preference_data, UI.aspectratio_size)


        # =============== MOUSE LOGIC =============== #
        if clickable_mouse:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
        else:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

    pygame_widgets.update(events)
    drawblit(black_fading, (0, 0))
    black_fading.set_alpha(fading_value)
    WINDOW.flip()
    clock.tick(60)

print("goodbye!")
pygame.quit()
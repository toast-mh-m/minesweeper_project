from settings import *
import math, minesweeper, configurating, UI

def window_offscreen():
    for i, position in enumerate(WINDOW.position):
        direction = FULL_W if i == 0 else FULL_H
        if position < 0 or position > direction - 250:
            tuple_converter = list(WINDOW.position)
            if direction == FULL_H:
                tuple_converter[i] = 50
            else:
                tuple_converter[i] = 0
            WINDOW.position = tuple(tuple_converter)

# ==================== EVENTS ==================== #

def QUIT(ev):
    if ev.type == pygame.QUIT:
        return False
    else:
        return True

def TICKING_TIMER(timer_active):
    if timer_active:
        compare_time = minesweeper.minesweeper_time
        minesweeper.minesweeper_time += 1/60

        if int(compare_time) != int(math.trunc(minesweeper.minesweeper_time)) and minesweeper.minesweeper_time != 0:
            tick_sfx.play()

def RESTARTING():
    minesweeper.mines = minesweeper.total_mines
    minesweeper.tiles = []
    minesweeper.sweeper_map = []
    minesweeper.sweeper_map_location = []
    minesweeper.minesweeper_time = 0
    configurating.make_tiles(minesweeper.num_rows, minesweeper.num_columns, tile_sheet, minesweeper.tile_scale, screen_width, screen_height, minesweeper.Tile, minesweeper.tiles, minesweeper.sweeper_map, minesweeper.sweeper_map_location, minesweeper.mines)

    for tile in minesweeper.tiles:
        tile.interactable = True

    return False

def choosing_aspect_ratio(AR_right_button, mouse_pos, data, AR_size):
    with open("info.txt", "a"):
        if AR_right_button.rect.collidepoint(mouse_pos):
            new_index = int(data[3][13]) + 1
        else:
            new_index = int(data[3][13]) - 1

        if new_index == 9:
            new_index = 0
        elif new_index == -1:
            new_index = 8

        new_size = window_sizes[new_index]
        data[3] = f"WindowIndex: {str(new_index)}\n"
        data[2] = f"AspectRatio: {new_size}\n"

    if len(data[2][13:]) - 1 == 7: # 3num x 3num
        first_cut_num_one, first_cut_num_two = 13, 16
        second_cut_num_one, second_cut_num_two = 17, 20
    elif len(data[2][13:]) - 1 == 8: # 4num x 3num / 4num
        first_cut_num_one, first_cut_num_two = 13, 17
        second_cut_num_one, second_cut_num_two = 18, 21
    else: # 4num x 4num
        first_cut_num_one, first_cut_num_two = 13, 17
        second_cut_num_one, second_cut_num_two = 18, 22

    first_cut = int((data[2][first_cut_num_one:first_cut_num_two]).replace("x", " "))
    second_cut = int((data[2][second_cut_num_one:second_cut_num_two]).replace("x", " "))
    match new_index:
        case 0:
            aspect_text = "  " + data[2][13:]
        case 1 | 2 | 3 | 4:
            aspect_text = " " + data[2][13:]
        case _:
            aspect_text = data[2][13:]

    if first_cut < FULL_W and second_cut < FULL_H:
        WINDOW.size = (first_cut, second_cut)
        screen_width, temp_width, screen_height, temp_height = first_cut, first_cut, second_cut, second_cut
        AR_size.text = UI.fontrendering(aspect_text, 18, WHITE)
        AR_size.base_text = aspect_text
    elif first_cut > FULL_W or second_cut > FULL_H:
        result = ''
        for c in aspect_text:
            result = result + c + '\u0336'
        result = result[:-1]
        AR_size.text = UI.fontrendering(result, 18, LIGHTGRAY)
        AR_size.base_text = result

    WINDOW.position = pygame.WINDOWPOS_CENTERED
    return screen_width, screen_height, temp_width, temp_height
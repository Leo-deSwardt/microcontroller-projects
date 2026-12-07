from diamond import Diamond, handle_collision
from spiral_box import draw_spiral_box
from tesseract import draw_tesseract
from fancy_clock import draw_clock
from dino_game import setup_dino, update_dino, draw_dino


def setup_mode(mode, WIDTH, HEIGHT):
    if mode == 1:
        return {"diamonds": [Diamond(WIDTH, HEIGHT, (49,17,30,30), "left"), Diamond(WIDTH, HEIGHT, (49,17,30,30), "right")]}
    elif mode == 2:
        return {"diamonds": [Diamond(WIDTH, HEIGHT) for _ in range(5)]}
    elif mode == 3:
        return {"diamonds": [Diamond(WIDTH, HEIGHT, center=True)]}
    elif mode == 4 or mode == 5:
        return {}
    elif mode == 6:
        return {}
    elif mode == 7:
        return setup_dino(WIDTH, HEIGHT)
    return {}


def update_mode(mode, state):
    if mode in (1, 2, 3):
        if "diamonds" in state:
            for d in state["diamonds"]:
                if mode == 3:
                    d.angle_x += 0.05
                    d.angle_y += 0.02
                else:
                    d.update(128, 64, has_box=(mode==1), box=(49,17,30,30))
            if len(state["diamonds"]) > 1:
                for i in range(len(state["diamonds"])):
                    for j in range(i+1, len(state["diamonds"])):
                        handle_collision(state["diamonds"][i], state["diamonds"][j])
    elif mode == 7:
        reset = update_dino(state)
        if reset:
            state.clear()
            state.update(setup_dino(128, 64))


def draw_mode(mode, display, state):
    if mode == 1:
        draw_spiral_box(display, 128, 64)
    elif mode == 4:
        draw_tesseract(display, 128, 64)
    elif mode == 6:
        draw_clock(display, 128, 64)
    elif mode == 7:
        draw_dino(display, state)
    if "diamonds" in state:
        for d in state["diamonds"]:
            d.draw(display)

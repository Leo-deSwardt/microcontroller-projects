from machine import Pin
from time import sleep_ms, ticks_ms
import random

# ==== DINO SPRITE ====
DINO = [
    "10001",
    "10001",
    "01110",
    "01110",
    "11111",
    "01110",
    "01110",
    "01110",
]
DINO_WIDTH = 5
DINO_HEIGHT = len(DINO)

# ==== CACTUS SPRITE ====
CACTUS = [
    "010",
    "010",
    "010",
    "010",
    "010",
    "010",
    "111",
    "010",
    "010",
    "010",
    "010",
    "010",
]
CACTUS_WIDTH = 3
CACTUS_HEIGHT = len(CACTUS)

# ==== GAME SETTINGS ====
GROUND_Y = 52
GRAVITY = 0.8
JUMP_STRENGTH = -5
CACTUS_SPEED = 3
CACTUS_SPACING = 80  # minimum spacing between cacti

# Button for jumping
button = Pin(1, Pin.IN, Pin.PULL_UP)


# ==== DRAW FUNCTION ====
def draw_sprite(display, sprite, x, y):
    for dy, row in enumerate(sprite):
        for dx, pixel in enumerate(row):
            if pixel == "1":
                display.pixel(x + dx, y - dy, 1)


# ==== SETUP ====
def setup_dino(WIDTH, HEIGHT):
    return {
        "dino_y": GROUND_Y,
        "dino_vel": 0,
        "cactus_positions": [128, 128 + CACTUS_SPACING],
        "score": 0,
        "game_over": False,
    }


# ==== UPDATE ====
def update_dino(state):
    dino_y = state["dino_y"]
    dino_vel = state["dino_vel"]
    cactus_positions = state["cactus_positions"]
    score = state["score"]
    game_over = state["game_over"]

    # Handle game over delay and restart
    if game_over:
        if "game_over_time" not in state:
            state["game_over_time"] = ticks_ms()
        elif ticks_ms() - state["game_over_time"] > 2000:
            # Reset everything
            state.clear()
            state.update(setup_dino(128, 64))
        return False

    # Gradually increase speed
    speed = CACTUS_SPEED + (score * 0.1)

    # Jump
    if not button.value() and dino_y >= GROUND_Y:
        dino_vel = JUMP_STRENGTH

    # Apply gravity
    dino_y += dino_vel
    dino_vel += GRAVITY
    if dino_y >= GROUND_Y:
        dino_y = GROUND_Y
        dino_vel = 0

    # Move cacti and randomize spacing
    for i in range(len(cactus_positions)):
        cactus_positions[i] -= speed
        if cactus_positions[i] < -CACTUS_WIDTH:
            extra = random.randint(0, 40)  # uneven spacing but never closer
            cactus_positions[i] = max(cactus_positions) + CACTUS_SPACING + extra
            score += 1

    # Collision detection
    for cx in cactus_positions:
        dino_left = 10
        dino_top = int(dino_y) - DINO_HEIGHT + 1
        dino_right = dino_left + DINO_WIDTH
        dino_bottom = int(dino_y)

        cactus_left = int(cx)
        cactus_top = GROUND_Y + 4 - CACTUS_HEIGHT
        cactus_right = cactus_left + CACTUS_WIDTH
        cactus_bottom = GROUND_Y + 4

        if (dino_right > cactus_left and
            dino_left < cactus_right and
            dino_bottom > cactus_top and
            dino_top < cactus_bottom):
            game_over = True
            state["game_over"] = True
            break

    # Save updated state
    state["dino_y"] = dino_y
    state["dino_vel"] = dino_vel
    state["cactus_positions"] = cactus_positions
    state["score"] = score
    state["game_over"] = game_over

    return False


# ==== DRAW ====
def draw_dino(display, state):
    display.hline(0, GROUND_Y + 4, 128, 1)  # ground line
    draw_sprite(display, DINO, 10, int(state["dino_y"]))  # draw dino

    # draw cacti
    for cx in state["cactus_positions"]:
        draw_sprite(display, CACTUS, int(cx), GROUND_Y + 15 - CACTUS_HEIGHT)

    # draw score
    display.text("SCORE:{}".format(state["score"]), 60, 0)

    if state["game_over"]:
        display.text("GAME OVER", 25, 30)

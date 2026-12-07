import math
from time import localtime

angle1 = 0
angle2 = 0
angle3 = 0

def draw_ring(display, cx, cy, radius, angle, step, reverse=False):
    step = step if not reverse else -step
    for i in range(0, 360, 10):
        a = math.radians(i) + angle
        x = int(cx + math.cos(a) * radius)
        y = int(cy + math.sin(a) * radius)
        display.pixel(x, y, 1)
        # Slight gap effect for style
        if (i // 10) % 2 == 0:
            x2 = int(cx + math.cos(a + step) * (radius - 1))
            y2 = int(cy + math.sin(a + step) * (radius - 1))
            display.pixel(x2, y2, 1)

def draw_clock(display, WIDTH, HEIGHT):
    global angle1, angle2, angle3
    cx = WIDTH // 2
    cy = HEIGHT // 2

    # Draw rotating rings
    draw_ring(display, cx, cy, 50, angle1, 0.3)
    draw_ring(display, cx, cy, 44, angle2, 0.2, reverse=True)
    draw_ring(display, cx, cy, 38, angle3, 0.15)

    # Update rotation speeds
    angle1 += 0.07
    angle2 -= 0.05
    angle3 += 0.09
    if angle1 > 2 * math.pi:
        angle1 = 0
    if angle2 < -2 * math.pi:
        angle2 = 0
    if angle3 > 2 * math.pi:
        angle3 = 0

    # Digital time (centered)
    t = localtime()
    h, m, s = t[3], t[4], t[5]
    time_str = "{:02d}:{:02d}:{:02d}".format(h, m, s)
    x = cx - (len(time_str) * 4)
    y = cy - 3
    display.text(time_str, x, y, 1)

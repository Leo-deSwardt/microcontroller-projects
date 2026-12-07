import math

spiral_angle = 0

def draw_spiral_box(display, WIDTH, HEIGHT):
    global spiral_angle
    box_size = 30
    box_x = (WIDTH - box_size) // 2
    box_y = (HEIGHT - box_size) // 2
    display.rect(box_x, box_y, box_size, box_size, 1)

    cx = box_x + box_size // 2
    cy = box_y + box_size // 2
    spiral_max_radius = box_size // 2 - 2
    spiral_speed = 0.2

    for arm in range(4):
        angle_offset = (2 * math.pi / 4) * arm
        last_x, last_y = cx, cy
        radius = 1
        angle = spiral_angle + angle_offset
        while radius < spiral_max_radius:
            wave = math.sin(radius * 0.4 + spiral_angle * 2) * 2
            r_mod = radius + wave
            x = int(cx + math.cos(angle) * r_mod)
            y = int(cy + math.sin(angle) * r_mod)
            display.line(last_x, last_y, x, y, 1)
            last_x, last_y = x, y
            angle += 0.25
            radius += 0.5
    spiral_angle += spiral_speed
    if spiral_angle > 2 * math.pi:
        spiral_angle = 0

    return (box_x, box_y, box_size, box_size)

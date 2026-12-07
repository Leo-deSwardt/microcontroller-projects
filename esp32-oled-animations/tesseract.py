import math

angle_4d = 0

def tesseract_vertices():
    v = []
    for x in (-1, 1):
        for y in (-1, 1):
            for z in (-1, 1):
                for w in (-1, 1):
                    v.append((x, y, z, w))
    return v

verts4d = tesseract_vertices()
tesseract_edges = []
for i in range(len(verts4d)):
    for j in range(i+1, len(verts4d)):
        if sum(a != b for a, b in zip(verts4d[i], verts4d[j])) == 1:
            tesseract_edges.append((i, j))

def draw_tesseract(display, WIDTH, HEIGHT):
    global angle_4d
    cx = WIDTH // 2
    cy = HEIGHT // 2
    scale = 28
    angle_4d += 0.05
    cos_a = math.cos(angle_4d)
    sin_a = math.sin(angle_4d)
    cos_b = math.cos(angle_4d * 0.7)
    sin_b = math.sin(angle_4d * 0.7)
    projected3d = []
    for x, y, z, w in verts4d:
        x1 = x * cos_a - w * sin_a
        w1 = x * sin_a + w * cos_a
        y1 = y * cos_b - z * sin_b
        z1 = y * sin_b + z * cos_b
        x2 = x1 * cos_b - z1 * sin_a * 0.6
        z2 = z1 * cos_a + x1 * sin_b * 0.6
        inv = math.sin(angle_4d * 0.5) * 0.7 + 1.5
        fov = 1 / (w1 * 0.5 + inv)
        x3d = x2 * fov * scale + cx
        y3d = y1 * fov * scale + cy
        projected3d.append((int(x3d), int(y3d)))
    for e in tesseract_edges:
        x0, y0 = projected3d[e[0]]
        x1, y1 = projected3d[e[1]]
        display.line(x0, y0, x1, y1, 1)

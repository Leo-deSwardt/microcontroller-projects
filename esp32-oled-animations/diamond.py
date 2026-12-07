import math, random

vertices = [
    (0, 1, 0),
    (-1, 0, -1),
    (1, 0, -1),
    (1, 0, 1),
    (-1, 0, 1),
    (0, -1, 0)
]

edges = [
    (0,1),(0,2),(0,3),(0,4),
    (5,1),(5,2),(5,3),(5,4),
    (1,2),(2,3),(3,4),(4,1)
]

def rotate_x(v, angle):
    x, y, z = v
    cos_a, sin_a = math.cos(angle), math.sin(angle)
    y2 = y * cos_a - z * sin_a
    z2 = y * sin_a + z * cos_a
    return (x, y2, z2)

def rotate_y(v, angle):
    x, y, z = v
    cos_a, sin_a = math.cos(angle), math.sin(angle)
    z2 = z * cos_a - x * sin_a
    x2 = z * sin_a + x * cos_a
    return (x2, y, z2)

class Diamond:
    def __init__(self, WIDTH, HEIGHT, box=None, start_side=None, center=False):
        if center:
            self.x = WIDTH // 2
            self.y = HEIGHT // 2
            self.vx = 0
            self.vy = 0
            self.scale = 20
        else:
            if start_side == "left":
                self.x = box[0] - 15
                self.vx = random.uniform(0.8, 1.2)
            elif start_side == "right":
                self.x = box[0] + box[2] + 15
                self.vx = random.uniform(-1.2, -0.8)
            else:
                self.x = random.uniform(10, WIDTH - 10)
                self.vx = random.uniform(-1.5, 1.5)
            self.y = random.uniform(10, HEIGHT - 10)
            self.vy = random.uniform(-1.2, 1.2)
            self.scale = random.uniform(8, 15)
        self.angle_x = random.uniform(0, 2*math.pi)
        self.angle_y = random.uniform(0, 2*math.pi)

    def update(self, WIDTH, HEIGHT, has_box=True, box=None):
        self.x += self.vx
        self.y += self.vy
        if self.x < 10 or self.x > WIDTH - 10:
            self.vx *= -1
        if self.y < 10 or self.y > HEIGHT - 10:
            self.vy *= -1
        if has_box and box:
            bx, by, bw, bh = box
            if bx - self.scale/2 < self.x < bx + bw + self.scale/2 and by - self.scale/2 < self.y < by + bh + self.scale/2:
                if self.x < bx or self.x > bx + bw:
                    self.vx *= -1
                if self.y < by or self.y > by + bh:
                    self.vy *= -1
        self.angle_x += 0.07
        self.angle_y += 0.03

    def draw(self, display):
        projected = []
        for v in vertices:
            r = rotate_x(v, self.angle_x)
            r = rotate_y(r, self.angle_y)
            x2d = int(self.x + r[0] * self.scale)
            y2d = int(self.y - r[1] * self.scale)
            projected.append((x2d, y2d))
        for e in edges:
            x0, y0 = projected[e[0]]
            x1, y1 = projected[e[1]]
            display.line(x0, y0, x1, y1, 1)

def handle_collision(d1, d2):
    dx = d1.x - d2.x
    dy = d1.y - d2.y
    dist2 = dx*dx + dy*dy
    min_dist = (d1.scale + d2.scale)**2 / 4
    if dist2 < min_dist:
        d1.vx, d2.vx = d2.vx, d1.vx
        d1.vy, d2.vy = d2.vy, d1.vy

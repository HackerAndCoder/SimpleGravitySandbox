import pygame, math

pygame.init()

WIDTH, HEIGHT = 800, 600

game_font = pygame.font.FontType(None, 26)

window = pygame.display.set_mode((800, 600))

game_clock = pygame.time.Clock()

class Colors:
    BLACK = (0, 0, 0)
    WHITE = (0, 0, 0)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)

class Vec2:
    def __init__(self, x = 0, y = 0):
        self.x : float = x
        self.y : float = y
    
    def array(self):
        return (self.x, self.y)

import math

# Tunables
G   = 1.0    # gravitational constant (tune for your world)
EPS = 1e-2   # softening length to avoid infinite force at r ≈ 0

class PhysicsBody:
    def __init__(self, pos=Vec2(0, 0), vel=Vec2(0, 0), mass=1000):
        self.pos = pos   # Vec2(x, y)
        self.vel = vel   # Vec2(vx, vy)
        self.mass = mass

    def _gravity_accel(self, bodies):
        """Return (ax, ay): net gravitational acceleration from all other bodies."""
        ax = ay = 0.0
        for other in bodies:
            if other is self:
                continue
            dx = other.pos.x - self.pos.x
            dy = other.pos.y - self.pos.y
            r2 = dx*dx + dy*dy + EPS*EPS
            inv_r3 = 1.0 / (r2 * math.sqrt(r2))   # = 1 / r^3
            s = G * other.mass * inv_r3
            ax += s * dx
            ay += s * dy
        return ax, ay
    
    def calculate_vel(self, bodies = None, dt=1.0):
        if bodies is None:
            bodies = []

        ax, ay = self._gravity_accel(bodies)

        self.vel.x += ax * dt
        self.vel.y += ay * dt

    def tick(self, dt=1.0):
        self.pos.x += self.vel.x * dt
        self.pos.y += self.vel.y * dt

        if self.pos.x > WIDTH:  self.pos.x = 0
        if self.pos.x < 0:      self.pos.x = WIDTH
        if self.pos.y > HEIGHT: self.pos.y = 0
        if self.pos.y < 0:      self.pos.y = HEIGHT
        
        return f"{self.vel.x} {self.vel.y}"


class DisplayObject:
    def __init__(self, body = PhysicsBody(), color = Colors.WHITE):
        self.body : PhysicsBody = body
        self.color = color
    
    def tick(self):
        pass

class Scene:
    def __init__(self):
        self.objects : list[DisplayObject] = []
        
        self.biggest_mass = 0
    
    def tick(self):
        self.biggest_mass = 0
        bodies = []
        for object in self.objects:
            bodies.append(object.body)
            if object.body.mass > self.biggest_mass:
                 self.biggest_mass = object.body.mass
            
        for object in self.objects:
            object.body.calculate_vel(bodies)
        
        for object in self.objects:
            debug = object.body.tick()
            if debug:
                window.blit(game_font.render(debug, False, Colors.GREEN), (object.body.pos.array()))
        
    def add_object(self, object : DisplayObject):
        self.objects.append(object)

global_scene = Scene()

test_object = DisplayObject(
    PhysicsBody(
        Vec2(
            100, 
            100
        ),
        mass=100
    )
)

test_object_2 = DisplayObject(
    PhysicsBody(
        Vec2(
            500, 
            100
        )
    )
)

global_scene.add_object(test_object)
global_scene.add_object(test_object_2)


while True:
    window.fill((0, 0, 0))
    game_clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEMOTION:
            if pygame.mouse.get_pressed()[0]:
                for object in global_scene.objects:
                    if math.dist((object.body.pos.x, object.body.pos.y), event.pos) < 10:
                        object.body.pos.x, object.body.pos.y = event.pos[0], event.pos[1]
    
    global_scene.tick()
    for object in global_scene.objects:
        body = object.body
        pygame.draw.circle(
            window, 
            (
                int(object.body.mass / global_scene.biggest_mass) * 200, 0, 0), 
            (
                body.pos.x, 
                body.pos.y
            ), 
            15
        )
    
    pygame.display.flip()
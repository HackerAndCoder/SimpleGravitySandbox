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

class PhysicsBody:
    def __init__(self, pos = Vec2(0, 0), dir = 0, velocity = 0, mass = 1):
        self.pos = pos
        self.dir = dir
        self.velocity = velocity
        self.mass = mass
    
    def tick(self, bodies = []):
        angle_rad = math.radians(self.dir)
        self.pos.x += math.cos(angle_rad) * self.velocity
        self.pos.y += math.sin(angle_rad) * self.velocity
        
        max_force_distance = 500
        max_gravity_force = 8
        
        ax, ay = self.pos.x, self.pos.y
        
        for body in bodies:
            dist = math.dist((body.pos.x, body.pos.y), (self.pos.x, self.pos.y))
            if dist > max_force_distance:
                pull = 0
            else:
                pull = (max_force_distance - dist) / (max_force_distance * max_gravity_force)
            
            ax = ax + (body.pos.x - ax) * pull
            ay = ay + (body.pos.y - ay) * pull
            
            
        # TEMP
        pygame.draw.circle(window, Colors.BLUE, (ax, ay), self.mass)
        self.pos.x = ax
        self.pos.y = ay
        return f"{ax} {ay}"
        
        # loop around the screen
        if self.pos.x > WIDTH:
            self.pos.x = 0
        if self.pos.x < 0:
            self.pos.x = WIDTH
        
        if self.pos.y > HEIGHT:
            self.pos.y = 0
        if self.pos.y < 0:
            self.pos.y = HEIGHT
        
        #print(f"{self.pos.x} {self.pos.y}")

class DisplayObject:
    def __init__(self, body = PhysicsBody(), color = Colors.WHITE):
        self.body : PhysicsBody = body
        self.color = color
    
    def tick(self):
        pass

class Scene:
    def __init__(self):
        self.objects : list[DisplayObject] = []
    
    def tick(self):
        bodies = []
        for object in self.objects:
            bodies.append(object.body)
        
        for object in self.objects:
            debug = object.body.tick(bodies)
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
        dir = 0,
        velocity = 0
    )
)

test_object_2 = DisplayObject(
    PhysicsBody(
        Vec2(
            500, 
            100
        ),
        dir = 0,
        velocity = 0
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
        pygame.draw.circle(window, (255, 255, 255), (body.pos.x, body.pos.y), body.mass * 10)
    
    pygame.display.flip()
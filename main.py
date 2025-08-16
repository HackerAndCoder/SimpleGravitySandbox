import pygame

pygame.init()

window = pygame.display.set_mode((800, 600))

class Colors:
    BLACK = (0, 0, 0)
    WHITE = (0, 0, 0)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)

class Vec2:
    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y

class Object:
    objects = []
    def __init__(self, pos : Vec2 = Vec2(0, 0), size = 10, color = Colors.WHITE):
        self.pos = pos
        self.size = size
        self.color = color
        Object.objects.append(self)

c = Object(Vec2(100, 100))


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
    
    for object in Object.objects:
        pygame.draw.circle(window, (255, 255, 255), (object.pos.x, object.pos.y), object.size)
    
    pygame.display.flip()
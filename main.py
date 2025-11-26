import pygame, sys
from scenes.menu import MenuScene
from scenes.base import BaseScene

class Game:
    def __init__(self):
        pygame.init()
        self.W, self.H = 1280, 720
        self.screen = pygame.display.set_mode((self.W, self.H))
        pygame.display.set_caption("The Last Base")
        self.clock = pygame.time.Clock()
        self.scene = MenuScene(self)

    def switch(self, name, **kwargs):
        if name == 'menu':
            self.scene = MenuScene(self)
        elif name == 'base':
            self.scene = BaseScene(self, **kwargs)

    def run(self):
        while True:
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                self.scene.handle_event(e)
            self.scene.update()
            self.scene.draw()
            pygame.display.flip()
            self.clock.tick(60)

if __name__ == '__main__':
    Game().run()

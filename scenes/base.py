import pygame

class BaseScene:
    def __init__(self, game, save=None):
        self.game = game
        self.save = save or {'player': {'name':'Survivor'}}
        self.font = pygame.font.SysFont(None, 36)

    def handle_event(self, e):
        if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
            self.game.switch('menu')

    def update(self):
        pass

    def draw(self):
        self.game.screen.fill((45,55,45))
        txt = self.font.render(f"Welcome, {self.save['player']['name']}!", True, (230,230,240))
        self.game.screen.blit(txt, (40,40))
        tip = self.font.render('This is a placeholder Base. Next step adds tutorial & gameplay.', True, (180,200,180))
        self.game.screen.blit(tip, (40,90))

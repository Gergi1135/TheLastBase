import pygame
from ui.buttons import Button
from ui.inputs import InputBox
from systems import save_load

class MenuScene:
    def __init__(self, game):
        self.game = game
        self.font_big = pygame.font.SysFont(None, 72)
        self.font_small = pygame.font.SysFont(None, 28)
        self.state = 'main'  # main/new/load/settings
        self.bg_image = self.load_and_fit_bg('assets/menu_bg.png')
        cx = game.W//2
        bw, bh = 280, 56
        y = game.H//2 - 120
        self.buttons = [
            Button('New Game', (cx-bw//2, y, bw, bh), self.go_new),
            Button('Load Game', (cx-bw//2, y+70, bw, bh), self.go_load),
            Button('Settings', (cx-bw//2, y+140, bw, bh), self.go_settings),
            Button('Exit', (cx-bw//2, y+210, bw, bh), self.exit)
        ]
        # New Game UI
        self.name_input = InputBox((cx-220, y-90, 440, 46), placeholder='Enter player name...')
        self.slot_buttons = [Button(f'Slot {s}', (cx-220 + (i%3)*145, y-20 + (i//3)*65, 135, 46), lambda s=s: self.create_slot(s)) for i,s in enumerate(save_load.SLOTS)]
        self.new_info = ''
        # Load UI
        self.load_buttons = []
        self.refresh_load_list()

    def load_and_fit_bg(self, path):
        try:
            img = pygame.image.load(path).convert()
            return pygame.transform.smoothscale(img, (self.game.W, self.game.H))
        except Exception:
            # fallback gradient
            surf = pygame.Surface((self.game.W, self.game.H))
            for i in range(self.game.H):
                shade = 30 + int(25 * (i/self.game.H))
                pygame.draw.line(surf, (shade,shade,shade+10), (0,i), (self.game.W,i))
            return surf

    # Navigation
    def go_new(self):
        self.state = 'new'
    def go_load(self):
        self.state = 'load'
    def go_settings(self):
        self.state = 'settings'
    def exit(self):
        pygame.quit(); raise SystemExit

    def refresh_load_list(self):
        saves = save_load.list_saves()
        self.load_buttons = []
        cx = self.game.W//2
        top = self.game.H//2 - 100
        for i,entry in enumerate(saves):
            label = entry['name'] or 'Empty'
            btn = Button(f"Slot {entry['slot']} - {label}", (cx-260, top + i*70, 520, 50), lambda s=entry['slot']: self.load_slot(s))
            self.load_buttons.append(btn)

    def create_slot(self, slot):
        # validate name
        name = self.name_input.text.strip() or 'Survivor'
        data = save_load.create_save(slot, name)
        self.new_info = f"Created Slot {slot} for {name}"
        # jump to Base
        self.game.switch('base', save=data)

    def load_slot(self, slot):
        data = save_load.load_save(slot)
        if data:
            self.game.switch('base', save=data)

    # Events
    def handle_event(self, e):
        if self.state == 'main':
            for b in self.buttons: b.handle_event(e)
        elif self.state == 'new':
            res = self.name_input.handle_event(e)
            for b in self.slot_buttons: b.handle_event(e)
        elif self.state == 'load':
            for b in self.load_buttons: b.handle_event(e)
        elif self.state == 'settings':
            pass

    def update(self):
        dt = self.game.clock.get_time()
        if self.state == 'new':
            self.name_input.update(dt)

    def draw(self):
        self.game.screen.blit(self.bg_image, (0,0))
        title = self.font_big.render('THE LAST BASE', True, (230,230,240))
        self.game.screen.blit(title, title.get_rect(center=(self.game.W//2, 140)))
        if self.state == 'main':
            for b in self.buttons: b.draw(self.game.screen)
            tip = self.font_small.render('Place any image at assets/menu_bg.png to auto-fit.', True, (200,200,210))
            self.game.screen.blit(tip, (20, self.game.H-40))
        elif self.state == 'new':
            self.name_input.draw(self.game.screen)
            info = self.font_small.render('Choose a save slot:', True, (230,230,240))
            self.game.screen.blit(info, (self.game.W//2 - 220, self.game.H//2 - 70))
            for b in self.slot_buttons: b.draw(self.game.screen)
            if self.new_info:
                msg = self.font_small.render(self.new_info, True, (200,230,200))
                self.game.screen.blit(msg, (self.game.W//2 - 220, self.game.H//2 + 120))
        elif self.state == 'load':
            info = self.font_small.render('Load an existing save:', True, (230,230,240))
            self.game.screen.blit(info, (self.game.W//2 - 200, self.game.H//2 - 140))
            for b in self.load_buttons: b.draw(self.game.screen)
        elif self.state == 'settings':
            msg = self.font_small.render('Settings placeholder. (Resolution, Audio, Controls coming later)', True, (230,230,240))
            self.game.screen.blit(msg, (self.game.W//2 - 360, self.game.H//2))

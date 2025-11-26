import pygame

class InputBox:
    def __init__(self, rect, placeholder="", font=None):
        self.rect = pygame.Rect(rect)
        self.text = ""
        self.placeholder = placeholder
        self.font = font or pygame.font.SysFont(None, 32)
        self.active = False
        self.cursor_visible = True
        self.cursor_timer = 0

    def handle_event(self, e):
        if e.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(e.pos)
        if not self.active: return
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_RETURN:
                return 'submit'
            elif e.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                if len(self.text) < 20:
                    self.text += e.unicode
        return None

    def update(self, dt):
        self.cursor_timer += dt
        if self.cursor_timer > 500:
            self.cursor_visible = not self.cursor_visible
            self.cursor_timer = 0

    def draw(self, surf):
        pygame.draw.rect(surf, (40,40,45), self.rect, border_radius=6)
        pygame.draw.rect(surf, (180,180,200), self.rect, 2, border_radius=6)
        txt = self.text if self.text else self.placeholder
        col = (230,230,245) if self.text else (150,150,160)
        label = self.font.render(txt, True, col)
        surf.blit(label, (self.rect.x+10, self.rect.y+10))
        if self.active and self.cursor_visible:
            cx = self.rect.x+10 + label.get_width()+2
            cy = self.rect.y+10
            pygame.draw.line(surf, (230,230,245), (cx, cy), (cx, cy+label.get_height()))

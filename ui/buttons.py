import pygame

class Button:
    def __init__(self, text, rect, onclick, font=None):
        self.text = text
        self.rect = pygame.Rect(rect)
        self.onclick = onclick
        self.font = font or pygame.font.SysFont(None, 36)
        self.hover = False

    def handle_event(self, e):
        if e.type == pygame.MOUSEMOTION:
            self.hover = self.rect.collidepoint(e.pos)
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            if self.rect.collidepoint(e.pos):
                self.onclick()

    def draw(self, surf):
        base_color = (50,50,55)
        hover_color = (75,75,85)
        border = (200,200,220)
        pygame.draw.rect(surf, hover_color if self.hover else base_color, self.rect, border_radius=8)
        pygame.draw.rect(surf, border, self.rect, 2, border_radius=8)
        label = self.font.render(self.text, True, (240,240,255))
        surf.blit(label, label.get_rect(center=self.rect.center))

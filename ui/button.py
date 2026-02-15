import pygame

class Button:
    def __init__(self, rect, text, font, 
                 color=(70, 130, 180), 
                 hover_color=(100, 160, 220), 
                 text_color=(255, 255, 255)):
        
        self.rect = pygame.Rect(rect)
        self.text = text
        self.font = font
        
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color
        
        self.is_hovered = False

    def draw(self, surface):
        #Detect hover
        mouse_pos = pygame.mouse.get_pos()
        self.is_hovered = self.rect.collidepoint(mouse_pos)

        #Choose color
        current_color = self.hover_color if self.is_hovered else self.color

        #Draw button
        pygame.draw.rect(surface, current_color, self.rect, border_radius=10)

        #Draw text centered
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.is_hovered:
                return True
        return False

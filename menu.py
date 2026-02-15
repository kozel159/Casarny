import pygame
from ui.button import Button

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont(None, 40)

        self.add_button = Button((490, 300, 300, 60), "Add Player", self.font)
        self.start_button = Button((490, 400, 300, 60), "Start Game", self.font)

    def draw(self):
        self.screen.fill((30, 30, 30))

        self.add_button.draw(self.screen)
        self.start_button.draw(self.screen)

    def handle_event(self, event):
        if self.add_button.handle_event(event):
            print("Add Player Clicked")

        if self.start_button.handle_event(event):
            print("Start Game Clicked")

import pygame
from player import Player
from menu import Menu

pygame.init()

#Base settings
font = pygame.font.SysFont(None, 40)
displayInfo = pygame.display.Info()
screenWidth, screenHeight = displayInfo.current_w, displayInfo.current_h
screen = pygame.display.set_mode((screenWidth, screenHeight)) #pygame.FULLSCREEN
clock = pygame.time.Clock()
running = True
gameState = "menu"

#Grid settings
rows, cols = 15, 15
cellSize = 80
margin = 100
gridWidth, gridHeight = cols * cellSize, rows * cellSize
startX, startY = (screenWidth - gridWidth) / 2, (screenHeight - gridHeight) / 2

#Camera settings
cameraX, cameraY = 0, 0
minCameraOffset, maxCameraOffset = -1000, 1000
cameraSpeed = 20
zoom = 0
zoomSpeed = 2

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        Menu.handle_event(event)

    screen.fill("black")

    if gameState == "menu":

        Menu.draw()

    elif gameState == "game":

        #setup camera movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:  
            cameraY += cameraSpeed
        if keys[pygame.K_s]:  
            cameraY -= cameraSpeed
        if keys[pygame.K_a]:  
            cameraX += cameraSpeed
        if keys[pygame.K_d]:  
            cameraX -= cameraSpeed
        if keys[pygame.K_q]:
            cellSize -= zoomSpeed
        if keys[pygame.K_e]:
            cellSize += zoomSpeed
        cameraX = min(max(cameraX, minCameraOffset), maxCameraOffset)
        cameraY = min(max(cameraY, minCameraOffset), maxCameraOffset)

        #setup grid
        for row in range(rows):
            for col in range(cols):
                x = startX + col * cellSize + cameraX
                y = startY + row * cellSize + cameraY
                pygame.draw.rect(screen, "white", (x, y, cellSize, cellSize), 2)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()

import pygame
pygame.init()

width,height=600,400
screen=pygame.display.set_mode((width,height))
pygame.display.set_caption("moving sprite with arrow keys")

white=(255,255,255)
blue=(0,0,255)

x=250
y=150
rectw=100
rectH=60
speed=5

done=False
while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True

    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        x-=speed
    if keys[pygame.K_RIGHT]:
        x+=speed
        if keys[pygame.K_UP]:
        y-=speed
        if keys[pygame.K_DOWN]:
        y+=speed

        screen.fill(white)
        pygame.draw.rect(screen,blue,(x,y,rectw,rectH))
        pygame.display.update()

pygame.quit()


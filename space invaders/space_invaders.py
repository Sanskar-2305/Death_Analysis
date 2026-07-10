
import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders Deluxe")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 28)
big = pygame.font.SysFont("Arial", 48)

WHITE=(255,255,255)
GREEN=(0,255,0)
RED=(255,70,70)
YELLOW=(255,255,0)
BLACK=(20,20,20)

player = pygame.Rect(WIDTH//2-25, HEIGHT-50, 50, 20)
bullets=[]
enemies=[]

score=0
lives=3
enemy_delay=40
spawn=0
running=True
game_started=False

def draw_text(msg,fnt,y,color=WHITE):
    img=fnt.render(msg,True,color)
    screen.blit(img,(WIDTH//2-img.get_width()//2,y))

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if not game_started and event.key==pygame.K_RETURN:
                game_started=True
            elif game_started and event.key==pygame.K_SPACE:
                bullets.append(pygame.Rect(player.centerx-2,player.top,4,12))

    if not game_started:
        screen.fill(BLACK)
        draw_text("SPACE INVADERS",big,180)
        draw_text("Move: Left / Right",font,270)
        draw_text("Shoot: SPACE",font,310)
        draw_text("Press ENTER to Start",font,380,YELLOW)
        pygame.display.flip()
        continue

    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left>0:
        player.x-=7
    if keys[pygame.K_RIGHT] and player.right<WIDTH:
        player.x+=7

    spawn+=1
    if spawn>=enemy_delay:
        enemies.append(pygame.Rect(random.randint(0,WIDTH-40),-20,40,20))
        spawn=0

    for b in bullets[:]:
        b.y-=10
        if b.bottom<0:
            bullets.remove(b)

    for e in enemies[:]:
        e.y+=3+score//10
        if e.top>HEIGHT:
            enemies.remove(e)
            lives-=1

    for b in bullets[:]:
        for e in enemies[:]:
            if b.colliderect(e):
                if b in bullets: bullets.remove(b)
                if e in enemies:
                    enemies.remove(e)
                    score+=1
                    if enemy_delay>15 and score%5==0:
                        enemy_delay-=2
                break

    if lives<=0:
        screen.fill(BLACK)
        draw_text("GAME OVER",big,200,RED)
        draw_text(f"Final Score: {score}",font,300)
        draw_text("Close the window to exit.",font,350)
        pygame.display.flip()
        continue

    screen.fill(BLACK)
    pygame.draw.rect(screen,GREEN,player)

    for b in bullets:
        pygame.draw.rect(screen,YELLOW,b)
    for e in enemies:
        pygame.draw.rect(screen,RED,e)

    screen.blit(font.render(f"Score: {score}",True,WHITE),(10,10))
    screen.blit(font.render(f"Lives: {lives}",True,WHITE),(680,10))

    pygame.display.flip()

pygame.quit()

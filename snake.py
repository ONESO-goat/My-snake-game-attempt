
import pygame
import random
import time


pygame.init()

apple_total = 0
rect_width = 25
rect_height = 25
circle_width = 13
colorstopic = "red", "blue", "pink", "purple","fuchsia","white", "brown", "green", "yellow", "gray","orange"
colors = random.choice(colorstopic)          
snake_color = random.choice(colorstopic)
clock = pygame.time.Clock()
player_pos = pygame.math.Vector2(100, 600)
screen_width = 1000
screen_height = 1200
score = 0
circle_width1 = 300
circle_height = 400
random_x = random.randint(0, circle_width1 - 1)
random_y = random.randint(0, circle_height - 1)

apple_moving = random_x, random_y
screen = pygame.display.set_mode((screen_width, screen_height))
#screen2 = pygame.display.set_mode((screen_width, screen_height))
speed = 200
dt = 0.5
apple = True
new_apple = False
player_view = True
#screen.fill("red")
#player = (0, 0, 0, 0)
running = True

while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
  screen.fill("black")

  
  keys = pygame.key.get_pressed()
  if keys[pygame.K_w] or keys[pygame.K_UP]:
    player_pos.y -= 1
  #if keys[pygame.K_UP] and keys[pygame.K_LEFT]:
    #player_pos == player_pos
  if keys[pygame.K_a] or keys[pygame.K_LEFT]:
    player_pos.x -= 1#speed*2/dt
  if keys[pygame.K_s] or keys[pygame.K_DOWN]:
    player_pos.y += 1#speed*2/dt
  if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
    player_pos.x += 1#speed*2/dt 
  if keys[pygame.K_ESCAPE]:
    running = False

  if player_view:
    player = pygame.draw.rect(screen, snake_color, (player_pos.x,player_pos.y, rect_width,rect_height))

  #if apple_design == True:
  if apple:
    apple_design = pygame.draw.circle(screen, colors, (random_x, random_y), circle_width)

  #if new_apple:
    #apple_design2 = pygame.draw.circle(screen,colors, (random_y, random_x), circle_width)

  if player.x <= random_x and player.y <= random_y and apple:
    score += 1
    apple = False
    #for x in random_x:
      #for y in random_y:
        #random.randint(random_y, random_y)
        #apple = True
    #apple = pygame.draw.circle(screen, colors, (random_y, random_x), circle_width)

    rect_width += 10
      #apple = True
    
    random.choice(colors)
    random_x = random.randint(0, circle_width1 - 1)
    random_y = random.randint(0, circle_height - 1)
    screen_width += 100
    screen_height += 100
    apple = True

      
  


  #pygame.display.update()

  if player_pos.x > 970 or player_pos.x < 0:
    #running = False
    print("GAME OVER")
    print(rect_width)
    print(f"YOUR SCORE IS: ", score)
    break
  elif player_pos.y>955 or player_pos.y < 1:
    #running = False
    print("GAME OVER")
    print(rect_width)
    print(f"YOUR SCORE IS: ",score)
    break

  pygame.display.update()
  
  

pygame.quit()
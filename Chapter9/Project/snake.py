import pygame
import sys
import random
import time

# 初始化
pygame.init()

# 蛇的移动速度
snake_speed = 10

# 窗口大小
window_x = 720
window_y = 480

# 颜色
green = (0, 255, 0)
white = (255, 255, 255)
pink = (255, 192, 203)
violet = (148, 0, 211)
red = (255, 0, 0)

game_window = pygame.display.set_mode((window_x, window_y))
pygame.display.set_caption("Snake")

# FPS（每秒帧数)控制器
fps = pygame.time.Clock()
# 初始化蛇的位置
snake_position = [100, 50]
# 初始化蛇的身体（前4块）
snake_body = [
    [100, 50],
    [90, 50],
    [80, 50],
    [70, 50]
]

# 初始化水果的位置
fruit_position_x = random.randint(0, 72) * 10
fruit_position_y = random.randint(0, 48) * 10
fruit_position = [fruit_position_x, fruit_position_y]
# 水果是否存在
fruit_spawn = True

# 初始方向
direction = 'RIGHT'
change_to = direction

# 初始分数
score = 0

# 显示分数
def show_score():
    score_font = pygame.font.SysFont('Arial', 20)
    score_text = score_font.render("Score: " + str(score), True, white)
    score_rect = score_text.get_rect()
    game_window.blit(score_text, score_rect)


def game_over():
    # 字体
    my_font = pygame.font.SysFont('Arial', 50)
    # 文字
    score_text = my_font.render("Votre store est: " + str(score), True, red)
    # 获取长方形（rect对象）
    score_rect = score_text.get_rect()
    score_rect.center = (360, 240)
    # 把文字贴上去
    game_window.blit(score_text, score_rect)
    # 补一次屏幕刷新
    pygame.display.flip()
    time.sleep(3)
    pygame.quit()
    sys.exit()



while True:
    # 游戏每一帧都会清空屏幕，然后重新绘制
    for event in pygame.event.get():
        # 判断是不是键盘按下事件
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                # 让蛇往上走
                change_to = 'UP'
            if event.key == pygame.K_DOWN:
                change_to = "DOWN"
            if event.key == pygame.K_LEFT:
                change_to = "LEFT"
            if event.key == pygame.K_RIGHT:
                change_to = 'RIGHT'
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 已经按了上键 但是同时此时的方向不能为下
    # != 不等于
    if change_to == 'UP' and direction != 'DOWN':
        direction = 'UP'
    if change_to == 'DOWN' and direction != 'UP':
        direction = 'DOWN'
    if change_to == 'LEFT' and direction != 'RIGHT':
        direction = 'LEFT'
    if change_to == 'RIGHT' and direction != 'LEFT':
        direction = 'RIGHT'

    if direction == 'UP':
        snake_position[1] = snake_position[1] - 10
    if direction == 'DOWN':
        snake_position[1] = snake_position[1] + 10
    if direction == 'LEFT':
        snake_position[0] = snake_position[0] - 10
    if direction == 'RIGHT':
        snake_position[0] = snake_position[0] + 10

    # 每次都让蛇变长 增长多一个格
    snake_body.insert(0, list(snake_position))

    # 当蛇吃到水果（两个的位置重叠时）
    if snake_position[0] == fruit_position[0] and snake_position[1] == fruit_position[1]:
        # 吃到水果就加分
        score = score + 1
        # 水果消失
        fruit_spawn = False
    # 如果没吃到，把蛇尾去掉，保证蛇一直是等长
    else:
        snake_body.pop()

    # not fruit_spawn 相当于 fruit_spawn == False
    # 如果水果消失
    if not fruit_spawn:
        # 重新生成水果
        fruit_position_x = random.randint(0, 72) * 10
        fruit_position_y = random.randint(0, 48) * 10
        fruit_position = [fruit_position_x, fruit_position_y]
    # 水果重新出现
    fruit_spawn = True
    # 修改背景色
    game_window.fill(pink)

    show_score()
    # 画蛇
    for pos in snake_body:
        pygame.draw.rect(game_window, green, pygame.Rect(pos[0], pos[1], 10, 10))

    # 蛇撞墙
    if snake_position[0] > window_x or snake_position[0] < 0:
        game_over()
    if snake_position[1] > window_y or snake_position[1] < 0:
        game_over()
    # 画水果
    pygame.draw.rect(game_window, white, pygame.Rect(fruit_position[0], fruit_position[1], 10, 10))
    # 刷新屏幕
    pygame.display.flip()

    # 每秒帧数/刷新率
    fps.tick(snake_speed)


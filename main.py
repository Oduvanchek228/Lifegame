import time
import pygame
from board import Board, coords
from button import Button

pygame.init()
pygame.display.set_caption('Life game')

print('Добро пожаловать в игру "Жизнь"!')
time.sleep(2)
while True:
    try:
        size = list(map(int, input('Введите длину и ширину клеточного поля через пробел: ').split()))
        if len(size) != 2 or size[0] <= 0 or size[1] <= 0: raise Exception
        break
    except:
        print('Неверный ввод. Попробуйте еще раз.')
        time.sleep(1)

field = Board(size[0], size[1])
width, height = 20 + (size[0] * 30), 90 + (size[1] * 30)
screen = pygame.display.set_mode((width, height))
screen.fill((255, 255, 255))
button = Button(width / 2 - (252 / 2), height - 70, 253, 64, '', 'media/button.png', 'media/button_red.png')
running = True
living = []

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos_x = pygame.mouse.get_pos()[0]
            pos_y = pygame.mouse.get_pos()[1]
            for coord in coords:
                if coords[coord] not in living:
                    if (pos_x > coord[0]) and (pos_x < coord[1]) and (pos_y > coord[2]) and (
                            pos_y < coord[3]):
                        pygame.draw.rect(screen, (0, 0, 0),
                                         (coord[0], coord[2], 30, 30))
                        living.append(coords[coord])
                else:
                    if (pos_x > coord[0]) and (pos_x < coord[1]) and (pos_y > coord[2]) and (
                            pos_y < coord[3]):
                        pygame.draw.rect(screen, (255, 255, 255),
                                         (coord[0], coord[2], 30, 30))
                        living.remove(coords[coord])

        if event.type == pygame.USEREVENT and event.button == button:
            all_neighbours = []
            for n, coord in enumerate(coords):
                # Список с соседними клетками клетки с кординатой coord:
                # coord[0] и coord[1] отвечают за перемещение влево/вправо, coord[2] и coord[3] - за вверх/вниз!!!!!
                # Когда мы хотим переместиться вправо или вниз, мы ПРИБАВЛЯЕМ 30, когда влево или вверх - ОТНИМАЕМ 30
                if not n:  # Начальная/левая верхняя клетка
                    neighbours = [coords[(coord[0] + 30, coord[1] + 30, coord[2], coord[3])],
                                  coords[(coord[0], coord[1], coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2] + 30, coord[3] + 30)]]
                elif n == size[0] - 1:  # Правая верхняя клетка
                    neighbours = [coords[(coord[0] - 30, coord[1] - 30, coord[2], coord[3])],
                                  coords[(coord[0] - 30, coord[1] - 30, coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0], coord[1], coord[2] + 30, coord[3] + 30)]]
                elif coord[2] == 10 and coord[3] == 40:  # Все клетки в первой строке поля
                    neighbours = [coords[(coord[0] - 30, coord[1] - 30, coord[2], coord[3])],
                                  coords[(coord[0] - 30, coord[1] - 30, coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0], coord[1], coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2], coord[3])]]
                elif n == size[0] * (size[1] - 1):  # Левая нижняя клетка
                    neighbours = [coords[(coord[0], coord[1], coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2], coord[3])]]
                elif n == (size[0] * size[1]) - 1:  # Последняя/правая нижняя клетка
                    neighbours = [coords[(coord[0] - 30, coord[1] - 30, coord[2], coord[3])],
                                  coords[(coord[0] - 30, coord[1] - 30, coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0], coord[1], coord[2] - 30, coord[3] - 30)]]
                elif coord[2] == 10 + (30 * (size[1] - 1)) and coord[3] == 40 + (
                        30 * (size[1] - 1)):  # Все клетки в последней строке поля
                    neighbours = [coords[(coord[0] - 30, coord[1] - 30, coord[2], coord[3])],
                                  coords[(coord[0] - 30, coord[1] - 30, coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0], coord[1], coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2], coord[3])]]
                elif n % size[0] == 0:  # Крайние левые клетки остальных строк
                    neighbours = [coords[(coord[0], coord[1], coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2], coord[3])],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0], coord[1], coord[2] + 30, coord[3] + 30)]]
                elif (n + 1) % size[0] == 0:  # Крайние правые клетки остальных строк
                    neighbours = [coords[(coord[0], coord[1], coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] - 30, coord[1] - 30, coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] - 30, coord[1] - 30, coord[2], coord[3])],
                                  coords[(coord[0] - 30, coord[1] - 30, coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0], coord[1], coord[2] + 30, coord[3] + 30)]]
                else:  # все остальные клетки
                    neighbours = [coords[(coord[0] - 30, coord[1] - 30, coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0], coord[1], coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2] - 30, coord[3] - 30)],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2], coord[3])],
                                  coords[(coord[0] + 30, coord[1] + 30, coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0], coord[1], coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0] - 30, coord[1] - 30, coord[2] + 30, coord[3] + 30)],
                                  coords[(coord[0] - 30, coord[1] - 30, coord[2], coord[3])]]

                check_neighbours = [neighbour in living for neighbour in neighbours]
                all_neighbours.append(sum(check_neighbours))

            for n, coord in enumerate(coords):
                # Живая клетка с менее чем двумя или более чем тремя живыми соседями умирает
                if coords[coord] in living and (all_neighbours[n] < 2 or all_neighbours[n] > 3):
                    pygame.draw.rect(screen, (255, 255, 255),
                                     (coord[0], coord[2], 30, 30))
                    living.remove(coords[coord])
                # Мертвая клетка с тремя соседями становится живой
                elif coords[coord] not in living and all_neighbours[n] == 3:
                    pygame.draw.rect(screen, (0, 0, 0),
                                     (coord[0], coord[2], 30, 30))
                    living.append(coords[coord])

        button.handle_event(event)

    field.render(screen)
    button.check_hover(pygame.mouse.get_pos())
    button.render(screen)

    pygame.display.flip()

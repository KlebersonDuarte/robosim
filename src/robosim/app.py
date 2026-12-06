import random

import pygame

from robosim.grid import Grid
from robosim.robot import Robot
from robosim.sensors import axis_distances

CELL = 28
COLS, ROWS = 24, 18
PANEL = 240
BG = (18, 24, 31)
OPEN = (38, 48, 57)
WALL = (100, 115, 126)
ROBOT = (83, 190, 255)
GOAL = (90, 205, 120)
PATH = (235, 193, 85)
TEXT = (238, 242, 245)


def create_world(seed: int = 20) -> Grid:
    rng = random.Random(seed)
    blocked = set()
    # Barreiras curtas; não bloqueamos a área inicial do robô.
    for _ in range(62):
        cell = (rng.randrange(2, COLS - 1), rng.randrange(ROWS))
        if cell not in {(1, 1), (COLS - 2, ROWS - 2)}:
            blocked.add(cell)
    return Grid(COLS, ROWS, blocked)


def main():
    pygame.init()
    screen = pygame.display.set_mode((COLS * CELL + PANEL, ROWS * CELL))
    pygame.display.set_caption("RoboSim - navegação 2D")
    font = pygame.font.SysFont("consolas", 15)
    title_font = pygame.font.SysFont("consolas", 19, bold=True)
    clock = pygame.time.Clock()
    grid = create_world()
    robot = Robot((1, 1), [])
    goal = (COLS - 2, ROWS - 2)
    robot.plan(grid, goal)
    paused = False
    manual = False
    last_step = 0
    running = True
    while running:
        now = pygame.time.get_ticks()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    grid = create_world()
                    robot = Robot((1, 1), [])
                    goal = (COLS - 2, ROWS - 2)
                    robot.plan(grid, goal)
                elif event.key == pygame.K_m:
                    manual = not manual
                elif event.key == pygame.K_n and not paused:
                    robot.step()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if mx < COLS * CELL:
                    cell = (mx // CELL, my // CELL)
                    if event.button == 1 and cell != robot.position and grid.passable(cell):
                        goal = cell
                        robot.plan(grid, goal)
                    elif event.button == 3 and cell != robot.position and cell != goal:
                        if cell in grid.blocked:
                            grid.blocked.remove(cell)
                        else:
                            grid.blocked.add(cell)
                        robot.plan(grid, goal)
        if not paused and not manual and now - last_step > 170:
            robot.step()
            last_step = now
        screen.fill(BG)
        for y in range(ROWS):
            for x in range(COLS):
                rect = pygame.Rect(x * CELL, y * CELL, CELL - 1, CELL - 1)
                pygame.draw.rect(screen, WALL if (x, y) in grid.blocked else OPEN, rect)
        for cell in robot.path:
            pygame.draw.rect(
                screen, PATH, (cell[0] * CELL + 7, cell[1] * CELL + 7, CELL - 14, CELL - 14)
            )
        pygame.draw.rect(screen, GOAL, (goal[0] * CELL + 4, goal[1] * CELL + 4, CELL - 8, CELL - 8))
        rx, ry = robot.position
        pygame.draw.circle(screen, ROBOT, (rx * CELL + CELL // 2, ry * CELL + CELL // 2), CELL // 3)
        # Mostra os sensores como valores no painel; cada valor está em células livres.
        distances = axis_distances(grid, robot.position)
        px = COLS * CELL + 14
        items = [
            "ROBOSIM",
            "",
            "Clique esquerdo: destino",
            "Clique direito: parede",
            "Espaco: pausar",
            "M: modo manual",
            "N: passo manual",
            "R: reiniciar",
            "",
            f"Posicao: {robot.position}",
            f"Destino: {goal}",
            f"Rota restante: {len(robot.path)}",
            "",
            "SENSORES (celulas)",
            f"Cima: {distances['cima']}",
            f"Baixo: {distances['baixo']}",
            f"Esquerda: {distances['esquerda']}",
            f"Direita: {distances['direita']}",
            "",
            "Status: " + ("pausado" if paused else "ativo"),
            "ESC: sair",
        ]
        for i, item in enumerate(items):
            active_font = title_font if i == 0 else font
            screen.blit(active_font.render(item, True, TEXT), (px, 14 + i * 25))
        if goal != robot.position and not robot.path:
            screen.blit(font.render("Sem caminho ate o destino", True, (255, 130, 120)), (px, 560))
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()


if __name__ == "__main__":
    main()

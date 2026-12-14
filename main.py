
import asyncio
import pygame
import sys
from pathlib import Path

from settings import *
from menu import Menu


# --------------------------------------------------
# RUTAS
# --------------------------------------------------

BASE_DIR = Path(__file__).parent


# --------------------------------------------------
# INICIALIZACIÓN
# --------------------------------------------------

# En el navegador, el audio no puede inicializarse antes de una interacción
# del usuario. Inicializamos sólo los módulos necesarios para dibujar.
pygame.display.init()
pygame.font.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)

clock = pygame.time.Clock()
menu = Menu()


# --------------------------------------------------
# COLORES Y FUENTES
# --------------------------------------------------

BACKGROUND = (18, 13, 35)
PANEL = (35, 23, 61)
PINK = (255, 125, 190)
CYAN = (120, 220, 255)
WHITE = (245, 240, 255)
GRAY = (180, 170, 195)
GREEN = (120, 230, 160)
RED = (255, 110, 130)

title_font = pygame.font.SysFont("arial", 38, bold=True)
question_font = pygame.font.SysFont("arial", 27, bold=True)
button_font = pygame.font.SysFont("arial", 22, bold=True)
small_font = pygame.font.SysFont("arial", 18)


# --------------------------------------------------
# PREGUNTA DE PRUEBA
# --------------------------------------------------

question = "She _____ to school every day."

answers = ["GO", "GOES", "GOING", "GONE"]
correct_answer = "GOES"

selected_answer = None
answer_result = None


# --------------------------------------------------
# BOTONES DE RESPUESTA
# --------------------------------------------------

answer_buttons = []

button_width = 300
button_height = 75

horizontal_spacing = 35
vertical_spacing = 25

total_width = button_width * 2 + horizontal_spacing
start_x = (SCREEN_WIDTH - total_width) // 2
start_y = 325

for i, answer in enumerate(answers):

    column = i % 2
    row = i // 2

    x = start_x + column * (button_width + horizontal_spacing)
    y = start_y + row * (button_height + vertical_spacing)

    rect = pygame.Rect(x, y, button_width, button_height)

    answer_buttons.append({
        "rect": rect,
        "answer": answer
    })


# --------------------------------------------------
# DIBUJAR PANEL
# --------------------------------------------------

def draw_panel():

    screen.fill(BACKGROUND)

    panel = pygame.Rect(
        45,
        35,
        SCREEN_WIDTH - 90,
        SCREEN_HEIGHT - 70
    )

    pygame.draw.rect(
        screen,
        PANEL,
        panel,
        border_radius=20
    )

    pygame.draw.rect(
        screen,
        PINK,
        panel,
        width=2,
        border_radius=20
    )


# --------------------------------------------------
# PANTALLA DEL CUESTIONARIO
# --------------------------------------------------

def draw_game():

    draw_panel()

    title = title_font.render("ENGLISH QUIZ", True, PINK)

    screen.blit(
        title,
        title.get_rect(center=(SCREEN_WIDTH // 2, 85))
    )

    question_surface = question_font.render(question, True, WHITE)

    screen.blit(
        question_surface,
        question_surface.get_rect(center=(SCREEN_WIDTH // 2, 205))
    )

    mouse_pos = pygame.mouse.get_pos()

    for button in answer_buttons:

        rect = button["rect"]
        answer = button["answer"]

        color = (75, 48, 105)
        border_color = PINK

        if answer_result is not None:

            if answer == correct_answer:
                border_color = GREEN

            elif answer == selected_answer:
                border_color = RED

        elif rect.collidepoint(mouse_pos):

            color = (90, 60, 125)
            border_color = CYAN

        pygame.draw.rect(
            screen,
            color,
            rect,
            border_radius=12
        )

        pygame.draw.rect(
            screen,
            border_color,
            rect,
            width=2,
            border_radius=12
        )

        text = button_font.render(answer, True, WHITE)

        screen.blit(
            text,
            text.get_rect(center=rect.center)
        )

    if answer_result is not None:

        if answer_result:
            message = "CORRECT! Well done!"
            color = GREEN
        else:
            message = "Not quite! The answer is GOES."
            color = RED

        result_text = button_font.render(message, True, color)

        screen.blit(
            result_text,
            result_text.get_rect(
                center=(SCREEN_WIDTH // 2, 535)
            )
        )

    back_text = small_font.render(
        "Press ESC to return to menu",
        True,
        GRAY
    )

    screen.blit(
        back_text,
        (65, SCREEN_HEIGHT - 55)
    )


# --------------------------------------------------
# PANTALLA HOW TO PLAY
# --------------------------------------------------

def draw_help():

    draw_panel()

    title = title_font.render("HOW TO PLAY", True, PINK)

    screen.blit(
        title,
        title.get_rect(center=(SCREEN_WIDTH // 2, 105))
    )

    instructions = [
        "Welcome to Touhou English Quiz!",
        "",
        "1. Read the English sentence carefully.",
        "2. Choose the correct answer.",
        "3. Earn points for every correct answer.",
        "4. Try to build a combo!",
        "",
        "Be careful: you have limited time!"
    ]

    y = 195

    for line in instructions:

        text = small_font.render(line, True, WHITE)

        screen.blit(
            text,
            text.get_rect(center=(SCREEN_WIDTH // 2, y))
        )

        y += 38

    back_text = small_font.render(
        "Press ESC to return to menu",
        True,
        CYAN
    )

    screen.blit(
        back_text,
        back_text.get_rect(
            center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 90)
        )
    )


# --------------------------------------------------
# BUCLE PRINCIPAL ASÍNCRONO
# --------------------------------------------------

async def main():

    global selected_answer, answer_result

    running = True
    game_state = "menu"

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            # ESC: regresar al menú.
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    if game_state != "menu":

                        game_state = "menu"

            # MENÚ PRINCIPAL
            if game_state == "menu":

                action = menu.handle_event(event)

                if action == "quit":
                    running = False

                elif action == "play":

                    selected_answer = None
                    answer_result = None

                    game_state = "game"

                elif action == "help":

                    game_state = "help"

            # CUESTIONARIO
            elif game_state == "game":

                if (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                ):

                    if answer_result is None:

                        for button in answer_buttons:

                            if button["rect"].collidepoint(event.pos):

                                selected_answer = button["answer"]

                                answer_result = (
                                    selected_answer == correct_answer
                                )

        # DIBUJAR PANTALLA
        if game_state == "menu":

            menu.update()
            menu.draw(screen)

        elif game_state == "game":

            draw_game()

        elif game_state == "help":

            draw_help()

        pygame.display.flip()
        clock.tick(FPS)

        # IMPORTANTE PARA PYGBAG:
        # Cede el control al navegador.
        await asyncio.sleep(0)


# --------------------------------------------------
# EJECUCIÓN
# --------------------------------------------------

asyncio.run(main())

pygame.quit()
sys.exit()

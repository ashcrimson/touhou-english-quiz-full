
import asyncio
import pygame
import sys
from pathlib import Path

from settings import *
from menu import Menu
from questions import get_random_exercise


# --------------------------------------------------
# RUTAS
# --------------------------------------------------

BASE_DIR = Path(__file__).parent


# --------------------------------------------------
# INICIALIZACIÓN
# --------------------------------------------------

pygame.display.init()
pygame.font.init()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)

clock = pygame.time.Clock()
menu = Menu()


# --------------------------------------------------
# AUDIO
# --------------------------------------------------

AUDIO_DIR = BASE_DIR / "assets" / "audio"
MUSIC_START_SECONDS = 3.0
audio_ready = False
sounds = {}


def initialize_audio():
    global audio_ready, sounds

    if audio_ready:
        return True

    try:
        pygame.mixer.init(
            frequency=44100,
            size=-16,
            channels=2,
            buffer=2048
        )

        sounds = {
            "correct": pygame.mixer.Sound(str(AUDIO_DIR / "correct.ogg")),
            "miss": pygame.mixer.Sound(str(AUDIO_DIR / "miss.ogg")),
            "flip": pygame.mixer.Sound(str(AUDIO_DIR / "flip.ogg")),
        }

        audio_ready = True
        return True

    except (pygame.error, FileNotFoundError) as error:
        print(f"No se pudo inicializar el audio: {error}")
        return False


def play_music(filename):
    if not initialize_audio():
        return

    try:
        pygame.mixer.music.load(str(AUDIO_DIR / filename))
        pygame.mixer.music.play(-1, start=MUSIC_START_SECONDS)

    except pygame.error as error:
        print(f"No se pudo reproducir la música: {error}")


def play_sound(name):
    if initialize_audio() and name in sounds:
        sounds[name].play()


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

FONT_DIR = BASE_DIR / "assets" / "fonts"
FONT_PATH = FONT_DIR / "NotoSansCJKjp-Regular.otf"

title_font = pygame.font.Font(str(FONT_PATH), 38)
question_font = pygame.font.Font(str(FONT_PATH), 27)
button_font = pygame.font.Font(str(FONT_PATH), 22)
small_font = pygame.font.Font(str(FONT_PATH), 18)


# --------------------------------------------------
# ESTADO DEL JUEGO
# --------------------------------------------------

current_exercise = None
previous_type = None

question = ""
answers = []
correct_answer = ""

selected_answer = None
answer_result = None

score = 0
streak = 0
question_number = 0


# --------------------------------------------------
# BOTONES
# --------------------------------------------------

answer_buttons = []

button_width = 300
button_height = 58

horizontal_spacing = 35
vertical_spacing = 14

total_width = button_width * 2 + horizontal_spacing
start_x = (SCREEN_WIDTH - total_width) // 2
start_y = 285

for i in range(4):

    column = i % 2
    row = i // 2

    x = start_x + column * (button_width + horizontal_spacing)
    y = start_y + row * (button_height + vertical_spacing)

    answer_buttons.append({
        "rect": pygame.Rect(x, y, button_width, button_height),
        "answer": ""
    })


next_button = pygame.Rect(
    SCREEN_WIDTH // 2 - 125,
    510,
    250,
    40
)


# --------------------------------------------------
# CARGAR EJERCICIO
# --------------------------------------------------

def load_next_question():

    global current_exercise
    global previous_type
    global question
    global answers
    global correct_answer
    global selected_answer
    global answer_result
    global question_number

    current_exercise = get_random_exercise(previous_type)

    previous_type = current_exercise["type"]

    question = current_exercise["question"]
    answers = current_exercise["answers"]
    correct_answer = current_exercise["correct"]

    selected_answer = None
    answer_result = None

    question_number += 1

    for i, button in enumerate(answer_buttons):
        button["answer"] = answers[i]


# --------------------------------------------------
# INICIAR PARTIDA
# --------------------------------------------------

def start_game():

    global score, streak, question_number, previous_type

    score = 0
    streak = 0
    question_number = 0
    previous_type = None

    load_next_question()


# --------------------------------------------------
# REGISTRAR RESPUESTA
# --------------------------------------------------

def check_answer(answer):

    global selected_answer
    global answer_result
    global score
    global streak

    if answer_result is not None:
        return

    selected_answer = answer
    answer_result = answer == correct_answer

    if answer_result:
        score += 10
        streak += 1
        play_sound("correct")

    else:
        streak = 0
        play_sound("miss")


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
# TEXTO CON AJUSTE DE LÍNEA
# --------------------------------------------------

def draw_wrapped_text(text, font, color, x, y, max_width):

    words = text.split()
    lines = []
    current_line = ""

    for word in words:

        test_line = current_line + " " + word if current_line else word

        if font.size(test_line)[0] <= max_width:
            current_line = test_line

        else:
            lines.append(current_line)
            current_line = word

    if current_line:
        lines.append(current_line)

    for line in lines:

        surface = font.render(line, True, color)

        screen.blit(
            surface,
            surface.get_rect(center=(x, y))
        )

        y += font.get_linesize() + 3


# --------------------------------------------------
# PANTALLA DEL CUESTIONARIO
# --------------------------------------------------

def draw_game():

    draw_panel()

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    title = title_font.render("ENGLISH QUIZ", True, PINK)

    screen.blit(
        title,
        title.get_rect(center=(SCREEN_WIDTH // 2, 85))
    )

    mode_names = {
        "grammar": "GRAMMAR",
        "vocabulary": "VOCABULARY"
    }

    mode_name = mode_names[current_exercise["type"]]

    info = small_font.render(
        f"{mode_name}     QUESTION {question_number}     SCORE: {score}",
        True,
        CYAN
    )

    screen.blit(
        info,
        info.get_rect(center=(SCREEN_WIDTH // 2, 145))
    )

    # --------------------------------------------------
    # QUESTION
    # --------------------------------------------------

    draw_wrapped_text(
        question,
        question_font,
        WHITE,
        SCREEN_WIDTH // 2,
        215,
        SCREEN_WIDTH - 150
    )

    # --------------------------------------------------
    # ANSWER BUTTONS
    # --------------------------------------------------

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

    # --------------------------------------------------
    # RESULT PANEL
    # --------------------------------------------------

    if answer_result is not None:

        result_panel = pygame.Rect(
            75,
            425,
            SCREEN_WIDTH - 150,
            78
        )

        pygame.draw.rect(
            screen,
            (45, 31, 72),
            result_panel,
            border_radius=12
        )

        pygame.draw.rect(
            screen,
            (100, 75, 125),
            result_panel,
            width=1,
            border_radius=12
        )

        if answer_result:
            message = "CORRECT! Well done!"
            color = GREEN

        else:
            message = f"INCORRECT! Answer: {correct_answer}"
            color = RED

        result_text = button_font.render(message, True, color)

        screen.blit(
            result_text,
            result_text.get_rect(
                center=(SCREEN_WIDTH // 2, 443)
            )
        )

        explanation = current_exercise["explanation"]

        draw_wrapped_text(
            explanation,
            small_font,
            WHITE,
            SCREEN_WIDTH // 2,
            477,
            SCREEN_WIDTH - 190
        )

        # NEXT QUESTION BUTTON

        pygame.draw.rect(
            screen,
            (75, 48, 105),
            next_button,
            border_radius=10
        )

        pygame.draw.rect(
            screen,
            CYAN,
            next_button,
            width=2,
            border_radius=10
        )

        next_text = button_font.render(
            "NEXT QUESTION",
            True,
            WHITE
        )

        screen.blit(
            next_text,
            next_text.get_rect(center=next_button.center)
        )

    else:

        streak_text = small_font.render(
            f"CURRENT STREAK: {streak}",
            True,
            GRAY
        )

        screen.blit(
            streak_text,
            streak_text.get_rect(
                center=(SCREEN_WIDTH // 2, 475)
            )
        )

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    back_text = small_font.render(
        "Press ESC to return to menu",
        True,
        GRAY
    )

    screen.blit(
        back_text,
        (65, SCREEN_HEIGHT - 45)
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
        "1. Read the question carefully.",
        "2. Choose the correct answer.",
        "3. Earn 10 points for every correct answer.",
        "4. Build a streak with consecutive correct answers.",
        "5. Different exercise types appear randomly!",
        "",
        "Good luck!"
    ]

    y = 185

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

    running = True
    game_state = "menu"
    music_started = False

    while running:

        for event in pygame.event.get():

            if event.type in (pygame.MOUSEBUTTONDOWN, pygame.KEYDOWN):

                if not music_started:
                    play_music("Main Menu Theme.ogg")
                    music_started = True

            if event.type == pygame.QUIT:
                running = False

            # ESC: regresar al menú
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    if game_state != "menu":

                        game_state = "menu"
                        play_music("Main Menu Theme.ogg")

                        continue

            # MENÚ PRINCIPAL
            if game_state == "menu":

                action = menu.handle_event(event)

                if action == "quit":

                    if audio_ready:
                        pygame.mixer.music.stop()

                    running = False

                elif action == "play":

                    play_sound("flip")
                    play_music("game.ogg")

                    start_game()
                    game_state = "game"

                elif action == "help":

                    play_sound("flip")
                    play_music("howto.ogg")

                    game_state = "help"

            # CUESTIONARIO
            elif game_state == "game":

                # Seleccionar respuesta
                if (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                    and answer_result is None
                ):

                    for button in answer_buttons:

                        if button["rect"].collidepoint(event.pos):

                            check_answer(button["answer"])
                            break

                # Siguiente pregunta
                if answer_result is not None:

                    if (
                        event.type == pygame.MOUSEBUTTONDOWN
                        and event.button == 1
                        and next_button.collidepoint(event.pos)
                    ):

                        load_next_question()

                    elif (
                        event.type == pygame.KEYDOWN
                        and event.key in (pygame.K_SPACE, pygame.K_RETURN)
                    ):

                        load_next_question()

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

        # IMPORTANTE PARA PYGBAG
        await asyncio.sleep(0)


# --------------------------------------------------
# EJECUCIÓN
# --------------------------------------------------

asyncio.run(main())

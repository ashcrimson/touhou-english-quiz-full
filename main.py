
import asyncio
import pygame
from pathlib import Path

from settings import *
from menu import Menu
from game import GameSession
from ui import QuizUI
from results import ResultsScreen


# --------------------------------------------------
# PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).parent

AUDIO_DIR = BASE_DIR / "assets" / "audio"
FONT_DIR = BASE_DIR / "assets" / "fonts"

FONT_PATH = FONT_DIR / "NotoSansCJKjp-Regular.otf"

MUSIC_START_SECONDS = 3.0


# --------------------------------------------------
# INITIALIZATION
# --------------------------------------------------

pygame.display.init()
pygame.font.init()

screen = pygame.display.set_mode(
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

pygame.display.set_caption(TITLE)

clock = pygame.time.Clock()

menu = Menu()
quiz_ui = QuizUI()
results_ui = ResultsScreen()

game = None


# --------------------------------------------------
# COLORS AND FONTS
# --------------------------------------------------

BACKGROUND = (20, 17, 35)
BACKGROUND_LIGHT = (39, 29, 52)

WHITE = (250, 240, 225)
CREAM = (235, 218, 190)

RED = (205, 55, 65)
RED_LIGHT = (245, 105, 110)
RED_DARK = (115, 35, 48)

GOLD = (220, 180, 105)
GRAY = (170, 160, 170)

GREEN = (120, 210, 155)
CYAN = (120, 200, 220)

title_font = pygame.font.Font(
    str(FONT_PATH), 38
)

info_font = pygame.font.Font(
    str(FONT_PATH), 20
)

small_font = pygame.font.Font(
    str(FONT_PATH), 17
)

section_font = pygame.font.Font(
    str(FONT_PATH), 19
)

tiny_font = pygame.font.Font(
    str(FONT_PATH), 13
)


# --------------------------------------------------
# AUDIO
# --------------------------------------------------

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
            "correct": pygame.mixer.Sound(
                str(AUDIO_DIR / "correct.ogg")
            ),

            "miss": pygame.mixer.Sound(
                str(AUDIO_DIR / "miss.ogg")
            ),

            "flip": pygame.mixer.Sound(
                str(AUDIO_DIR / "flip.ogg")
            )
        }

        audio_ready = True

        return True

    except (pygame.error, FileNotFoundError) as error:

        print(f"Audio initialization failed: {error}")

        return False


def play_music(filename):

    if not initialize_audio():
        return

    try:

        pygame.mixer.music.load(
            str(AUDIO_DIR / filename)
        )

        pygame.mixer.music.play(
            -1,
            start=MUSIC_START_SECONDS
        )

    except pygame.error as error:

        print(f"Music playback failed: {error}")


def play_sound(name):

    if initialize_audio() and name in sounds:
        sounds[name].play()


def stop_music():

    if audio_ready:
        pygame.mixer.music.stop()


# --------------------------------------------------
# PANEL
# --------------------------------------------------

def draw_panel():

    screen.fill(BACKGROUND)

    panel_rect = pygame.Rect(
        35,
        25,
        SCREEN_WIDTH - 70,
        SCREEN_HEIGHT - 50
    )

    pygame.draw.rect(
        screen,
        (35, 23, 61),
        panel_rect,
        border_radius=22
    )

    pygame.draw.rect(
        screen,
        (255, 125, 190),
        panel_rect,
        width=2,
        border_radius=22
    )


# --------------------------------------------------
# HELP SCREEN
# --------------------------------------------------

def draw_help():

    screen.fill(BACKGROUND)

    # --------------------------------------------------
    # BACKGROUND DECORATION
    # --------------------------------------------------

    # Right-side subtle shading

    right_panel = pygame.Surface(
        (SCREEN_WIDTH // 2, SCREEN_HEIGHT),
        pygame.SRCALPHA
    )

    right_panel.fill((55, 32, 52, 65))

    screen.blit(
        right_panel,
        (SCREEN_WIDTH // 2, 0)
    )

    # Vertical ornamental lines

    pygame.draw.line(
        screen,
        RED_DARK,
        (55, 45),
        (55, SCREEN_HEIGHT - 45),
        2
    )

    pygame.draw.line(
        screen,
        GOLD,
        (61, 45),
        (61, SCREEN_HEIGHT - 45),
        1
    )

    pygame.draw.line(
        screen,
        RED_DARK,
        (SCREEN_WIDTH - 55, 45),
        (SCREEN_WIDTH - 55, SCREEN_HEIGHT - 45),
        2
    )

    # Decorative sun

    pygame.draw.circle(
        screen,
        (65, 31, 45),
        (650, 165),
        90
    )

    pygame.draw.circle(
        screen,
        (100, 43, 53),
        (650, 165),
        80,
        2
    )

    # Decorative dots

    decorations = [
        (105, 85, 3),
        (700, 85, 3),
        (120, 500, 2),
        (680, 500, 2),
        (200, 550, 2),
        (600, 550, 2)
    ]

    for x, y, radius in decorations:

        pygame.draw.circle(
            screen,
            GOLD,
            (x, y),
            radius
        )

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    heading = tiny_font.render(
        "幻想郷  •  GENSOKYO",
        True,
        GOLD
    )

    screen.blit(
        heading,
        heading.get_rect(
            center=(SCREEN_WIDTH // 2, 55)
        )
    )

    title = title_font.render(
        "HOW TO PLAY",
        True,
        WHITE
    )

    screen.blit(
        title,
        title.get_rect(
            center=(SCREEN_WIDTH // 2, 105)
        )
    )

    pygame.draw.line(
        screen,
        GOLD,
        (280, 140),
        (520, 140),
        2
    )

    pygame.draw.circle(
        screen,
        RED_LIGHT,
        (SCREEN_WIDTH // 2, 140),
        4
    )

    # --------------------------------------------------
    # INSTRUCTIONS
    # --------------------------------------------------

    # Section 1: Game rules

    section_title = section_font.render(
        "GAME RULES",
        True,
        RED_LIGHT
    )

    screen.blit(
        section_title,
        (115, 185)
    )

    rules = [
        "Answer 10 questions in each game.",
        "You have 15 seconds per question.",
        "Questions become harder as you progress.",
        "Answer quickly to earn bonus points."
    ]

    y = 220

    for line in rules:

        marker = pygame.draw.circle(
            screen,
            GOLD,
            (125, y + 9),
            3
        )

        text = small_font.render(
            line,
            True,
            CREAM
        )

        screen.blit(
            text,
            (145, y)
        )

        y += 32

    # Horizontal separator

    pygame.draw.line(
        screen,
        RED_DARK,
        (115, 355),
        (685, 355),
        1
    )

    # Section 2: Scoring

    scoring_title = section_font.render(
        "SCORING & COMBOS",
        True,
        RED_LIGHT
    )

    screen.blit(
        scoring_title,
        (115, 375)
    )

    scoring_rules = [
        "Correct answers earn points.",
        "Build combos to increase your score multiplier.",
        "Wrong answers and timeouts break your combo."
    ]

    y = 410

    for line in scoring_rules:

        pygame.draw.circle(
            screen,
            GOLD,
            (125, y + 9),
            3
        )

        text = small_font.render(
            line,
            True,
            CREAM
        )

        screen.blit(
            text,
            (145, y)
        )

        y += 28

    # --------------------------------------------------
    # CONTROLS
    # --------------------------------------------------

    controls = [
        ("MOUSE CLICK", "Select an answer"),
        ("SPACE / ENTER", "Next question"),
        ("ESC", "Return to main menu")
    ]

    start_x = 125
    control_y = 510

    for i, (key, description) in enumerate(controls):

        x = start_x + i * 205

        key_text = tiny_font.render(
            key,
            True,
            GOLD
        )

        description_text = tiny_font.render(
            description,
            True,
            GRAY
        )

        screen.blit(
            key_text,
            key_text.get_rect(
                center=(x + 75, control_y)
            )
        )

        screen.blit(
            description_text,
            description_text.get_rect(
                center=(x + 75, control_y + 22)
            )
        )

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    pygame.draw.line(
        screen,
        RED_DARK,
        (115, 555),
        (685, 555),
        1
    )

    back_text = small_font.render(
        "PRESS ESC TO RETURN",
        True,
        RED_LIGHT
    )

    screen.blit(
        back_text,
        back_text.get_rect(
            center=(SCREEN_WIDTH // 2, 575)
        )
    )


# --------------------------------------------------
# START GAME
# --------------------------------------------------

def start_game():

    global game

    game = GameSession()

    quiz_ui.update_answers(game)

    play_music("game.ogg")


# --------------------------------------------------
# SHOW RESULTS
# --------------------------------------------------

def show_results():

    results_ui.set_results(
        game.get_results()
    )

    play_music("results.ogg")

    return "results"


# --------------------------------------------------
# MAIN LOOP
# --------------------------------------------------

async def main():

    running = True

    game_state = "menu"

    music_started = False

    timeout_sound_played = False

    while running:

        delta_time = clock.tick(FPS) / 1000.0

        # ------------------------------------------
        # EVENTS
        # ------------------------------------------

        for event in pygame.event.get():

            if event.type in (
                pygame.MOUSEBUTTONDOWN,
                pygame.KEYDOWN
            ):

                if not music_started:

                    play_music("Main Menu Theme.ogg")

                    music_started = True

            if event.type == pygame.QUIT:

                running = False
                continue

            # --------------------------------------
            # ESCAPE
            # --------------------------------------

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    if game_state != "menu":

                        game_state = "menu"

                        play_music(
                            "Main Menu Theme.ogg"
                        )

                        continue

            # --------------------------------------
            # MAIN MENU
            # --------------------------------------

            if game_state == "menu":

                action = menu.handle_event(event)

                if action == "quit":

                    stop_music()
                    running = False

                elif action == "play":

                    play_sound("flip")

                    start_game()

                    timeout_sound_played = False

                    game_state = "game"

                elif action == "help":

                    play_sound("flip")

                    play_music("howto.ogg")

                    game_state = "help"

            # --------------------------------------
            # HELP
            # --------------------------------------

            elif game_state == "help":

                pass

            # --------------------------------------
            # GAME
            # --------------------------------------

            elif game_state == "game":

                action = quiz_ui.handle_event(
                    event,
                    game
                )

                if action is not None:

                    if action["action"] == "answer":

                        accepted = game.submit_answer(
                            action["answer"]
                        )

                        if accepted:

                            timeout_sound_played = False

                            if game.answer_result:
                                play_sound("correct")
                            else:
                                play_sound("miss")

                    elif action["action"] == "next":

                        advanced = game.advance()

                        if advanced:

                            if game.finished:

                                game_state = show_results()

                            else:

                                quiz_ui.update_answers(game)

                                timeout_sound_played = False

                                play_sound("flip")

                # Keyboard shortcut for next question

                if (
                    event.type == pygame.KEYDOWN
                    and game.answer_result is not None
                    and event.key in (
                        pygame.K_SPACE,
                        pygame.K_RETURN
                    )
                ):

                    advanced = game.advance()

                    if advanced:

                        if game.finished:

                            game_state = show_results()

                        else:

                            quiz_ui.update_answers(game)

                            timeout_sound_played = False

                            play_sound("flip")

            # --------------------------------------
            # RESULTS
            # --------------------------------------

            elif game_state == "results":

                action = results_ui.handle_event(event)

                if action == "replay":

                    play_sound("flip")

                    start_game()

                    timeout_sound_played = False

                    game_state = "game"

                elif action == "menu":

                    play_music("Main Menu Theme.ogg")

                    game_state = "menu"

        # ------------------------------------------
        # UPDATE
        # ------------------------------------------

        if game_state == "game":

            game.update(delta_time)

            # Timeout sound: play only once

            if (
                game.timed_out
                and not timeout_sound_played
            ):

                play_sound("miss")

                timeout_sound_played = True

        # ------------------------------------------
        # DRAW
        # ------------------------------------------

        if game_state == "menu":

            menu.update()
            menu.draw(screen)

        elif game_state == "help":

            draw_help()

        elif game_state == "game":

            quiz_ui.update_answers(game)

            quiz_ui.draw(
                screen,
                game
            )

        elif game_state == "results":

            results_ui.draw(screen)

        pygame.display.flip()

        # Required by Pygbag
        await asyncio.sleep(0)


# --------------------------------------------------
# EXECUTION
# --------------------------------------------------

asyncio.run(main())

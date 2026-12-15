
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

BACKGROUND = (18, 13, 35)
PANEL = (35, 23, 61)

PINK = (255, 125, 190)
CYAN = (120, 220, 255)

WHITE = (245, 240, 255)
GRAY = (180, 170, 195)

GREEN = (120, 230, 160)
YELLOW = (255, 220, 80)

title_font = pygame.font.Font(
    str(FONT_PATH), 38
)

info_font = pygame.font.Font(
    str(FONT_PATH), 20
)

small_font = pygame.font.Font(
    str(FONT_PATH), 17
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
        PANEL,
        panel_rect,
        border_radius=22
    )

    pygame.draw.rect(
        screen,
        PINK,
        panel_rect,
        width=2,
        border_radius=22
    )


# --------------------------------------------------
# HELP SCREEN
# --------------------------------------------------

def draw_help():

    draw_panel()

    title = title_font.render(
        "HOW TO PLAY",
        True,
        PINK
    )

    screen.blit(
        title,
        title.get_rect(
            center=(SCREEN_WIDTH // 2, 100)
        )
    )

    instructions = [
        "Welcome to Touhou English Quiz!",
        "",
        "1. Answer 10 questions in each game.",
        "2. You have 15 seconds per question.",
        "3. Answer quickly to earn bonus points.",
        "4. Build combos to increase your multiplier.",
        "5. Wrong answers break your combo.",
        "6. Try to get the highest score!",
        "",
        "Good luck!"
    ]

    y = 175

    for line in instructions:

        text = small_font.render(
            line,
            True,
            WHITE
        )

        screen.blit(
            text,
            text.get_rect(
                center=(SCREEN_WIDTH // 2, y)
            )
        )

        y += 34

    back_text = small_font.render(
        "Press ESC to return to menu",
        True,
        CYAN
    )

    screen.blit(
        back_text,
        back_text.get_rect(
            center=(SCREEN_WIDTH // 2, 535)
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

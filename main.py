import asyncio
import pygame
from pathlib import Path

from settings import *
from menu import Menu
from game import GameSession
from ui import QuizUI
from results import ResultsScreen


BASE_DIR = Path(__file__).parent
AUDIO_DIR = BASE_DIR / "assets" / "audio"
FONT_DIR = BASE_DIR / "assets" / "fonts"
IMAGE_DIR = BASE_DIR / "assets" / "images"
FONT_PATH = FONT_DIR / "NotoSansCJKjp-Regular.otf"
MUSIC_START_SECONDS = 3.0

# All quiz questions advance automatically after showing feedback.
# Set AUTO_ADVANCE_QUESTIONS to False to require the NEXT QUESTION button.
AUTO_ADVANCE_QUESTIONS = True
AUTO_ADVANCE_DELAY = 1.2  # seconds

pygame.display.init()
pygame.font.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()
menu = Menu()
quiz_ui = QuizUI()
results_ui = ResultsScreen()
game = None

BACKGROUND = (18, 13, 35)
PANEL = (35, 23, 61)
PINK = (255, 125, 190)
CYAN = (120, 220, 255)
WHITE = (245, 240, 255)
GRAY = (180, 170, 195)
GREEN = (120, 230, 160)
YELLOW = (255, 220, 80)

title_font = pygame.font.Font(str(FONT_PATH), 38)
info_font = pygame.font.Font(str(FONT_PATH), 20)
small_font = pygame.font.Font(str(FONT_PATH), 17)
cover_button_font = pygame.font.Font(str(FONT_PATH), 25)


def load_cover(filename):
    """Load a full-screen section illustration."""
    path = IMAGE_DIR / filename
    try:
        image = pygame.image.load(str(path)).convert()
        return pygame.transform.smoothscale(
            image, (SCREEN_WIDTH, SCREEN_HEIGHT)
        )
    except (pygame.error, FileNotFoundError) as error:
        print(f"Could not load section cover ({path}): {error}")
        return None


VOCABULARY_COVER = load_cover("vocabulary.png")
READING_COVER = load_cover("reading.png")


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
            "flip": pygame.mixer.Sound(str(AUDIO_DIR / "flip.ogg"))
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
        pygame.mixer.music.load(str(AUDIO_DIR / filename))
        pygame.mixer.music.play(-1, start=MUSIC_START_SECONDS)

    except pygame.error as error:
        print(f"Music playback failed ({filename}): {error}")


def play_sound(name):
    if initialize_audio() and name in sounds:
        sounds[name].play()


def stop_music():
    if audio_ready:
        pygame.mixer.music.stop()


def draw_panel():
    screen.fill(BACKGROUND)

    panel_rect = pygame.Rect(
        35, 25, SCREEN_WIDTH - 70, SCREEN_HEIGHT - 50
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


def draw_section_cover(cover):
    """Draw a section splash screen and its CONTINUE button."""
    if cover is not None:
        screen.blit(cover, (0, 0))
    else:
        screen.fill(BACKGROUND)

    # Keep the button legible without hiding the artwork.
    button_width = min(270, SCREEN_WIDTH - 40)
    button_height = 62
    button_rect = pygame.Rect(
        SCREEN_WIDTH - button_width - 28,
        SCREEN_HEIGHT - button_height - 24,
        button_width,
        button_height
    )

    pygame.draw.rect(
        screen, (28, 15, 48, 225), button_rect, border_radius=16
    )
    pygame.draw.rect(
        screen, PINK, button_rect, width=3, border_radius=16
    )

    label = cover_button_font.render("CONTINUE", True, WHITE)
    screen.blit(label, label.get_rect(center=button_rect.center))
    return button_rect


def cover_continue_event(event, button_rect):
    """Accept keyboard, mouse and touch input on the cover screen."""
    if event.type == pygame.KEYDOWN and event.key in (
        pygame.K_SPACE, pygame.K_RETURN
    ):
        return True

    if event.type == pygame.FINGERUP:
        touch_pos = (int(event.x * SCREEN_WIDTH), int(event.y * SCREEN_HEIGHT))
        return button_rect.collidepoint(touch_pos)

    if event.type == pygame.MOUSEBUTTONUP:
        return button_rect.collidepoint(event.pos)

    return False


def draw_help():
    draw_panel()

    title = title_font.render("HOW TO PLAY", True, PINK)
    screen.blit(
        title,
        title.get_rect(center=(SCREEN_WIDTH // 2, 100))
    )

    instructions = [
        "Welcome to Touhou English Quiz!",
        "",
        "1. Answer 20 questions in each game.",
        "2. The first 10 questions test grammar and vocabulary.",
        "3. Then read 3 stories and answer 10 questions.",
        "4. You have 15 seconds per question.",
        "5. Answer quickly to earn bonus points.",
        "6. Build combos to increase your multiplier.",
        "7. Wrong answers break your combo.",
        "",
        "Good luck!"
    ]

    y = 155

    for line in instructions:
        text_surface = small_font.render(line, True, WHITE)
        screen.blit(
            text_surface,
            text_surface.get_rect(center=(SCREEN_WIDTH // 2, y))
        )
        y += 34

    back_text = small_font.render(
        "Press ESC to return to menu",
        True,
        CYAN
    )

    screen.blit(
        back_text,
        back_text.get_rect(center=(SCREEN_WIDTH // 2, 535))
    )


def start_game():
    global game

    game = GameSession()
    quiz_ui.update_answers(game)
    play_music("game.ogg")


def show_results():
    results_ui.set_results(game.get_results())
    play_music("results.ogg")
    return "results"


def update_music_for_question():
    """Switch to Cirno's theme once, when question 11 begins."""
    if game.question_number == 11 and game.is_reading:
        play_music("Cirno's Theme.ogg")


async def main():
    running = True
    game_state = "menu"
    music_started = False
    timeout_sound_played = False
    answer_feedback_started = None
    last_touch_event = -1000
    ignore_next_mouse_up = False
    vocabulary_button_rect = pygame.Rect(
        0,
        0,
        0,
        0
    )
    reading_button_rect = pygame.Rect(
        0,
        0,
        0,
        0
    )

    def advance_answered_question():
        nonlocal game_state, timeout_sound_played, answer_feedback_started

        advanced = game.advance()
        answer_feedback_started = None

        if not advanced:
            return

        if game.finished:
            game_state = show_results()
            return

        update_music_for_question()
        quiz_ui.update_answers(game)
        timeout_sound_played = False
        play_sound("flip")

        if game.question_number == 11 and game.is_reading:
            game_state = "reading_cover"

    while running:
        delta_time = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            event_type = event.type

            if event_type in (
                pygame.FINGERDOWN,
                pygame.FINGERMOTION,
                pygame.FINGERUP
            ):
                last_touch_event = pygame.time.get_ticks()
            elif event_type in (
                pygame.MOUSEBUTTONDOWN,
                pygame.MOUSEBUTTONUP
            ):
                if pygame.time.get_ticks() - last_touch_event < 500:
                    continue

                if event_type == pygame.MOUSEBUTTONDOWN:
                    event = pygame.event.Event(
                        pygame.MOUSEBUTTONUP,
                        {"pos": event.pos, "button": event.button}
                    )
                    ignore_next_mouse_up = True
                elif ignore_next_mouse_up:
                    ignore_next_mouse_up = False
                    continue

            if event_type in (pygame.MOUSEBUTTONDOWN, pygame.KEYDOWN):
                if not music_started:
                    play_music("Main Menu Theme.ogg")
                    music_started = True

            if event.type == pygame.QUIT:
                running = False
                continue

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if game_state != "menu":
                        game_state = "menu"
                        play_music("Main Menu Theme.ogg")
                        continue

            if game_state == "menu":
                action = menu.handle_event(event)

                if action == "quit":
                    stop_music()
                    running = False

                elif action == "play":
                    play_sound("flip")
                    start_game()
                    timeout_sound_played = False
                    answer_feedback_started = None
                    game_state = "vocabulary_cover"

                elif action == "help":
                    play_sound("flip")
                    play_music("howto.ogg")
                    game_state = "help"

            elif game_state == "help":
                pass

            elif game_state == "vocabulary_cover":
                if cover_continue_event(event, vocabulary_button_rect):
                    play_sound("flip")
                    game_state = "game"

            elif game_state == "reading_cover":
                if cover_continue_event(event, reading_button_rect):
                    play_sound("flip")
                    game_state = "game"

            elif game_state == "game":
                action = quiz_ui.handle_event(event, game)

                if action is not None:

                    if action["action"] == "answer":
                        accepted = game.submit_answer(action["answer"])

                        if accepted:
                            timeout_sound_played = False
                            answer_feedback_started = pygame.time.get_ticks()

                            if game.answer_result:
                                play_sound("correct")
                                quiz_ui.start_confetti()
                            else:
                                play_sound("miss")
                                quiz_ui.start_miss_effect()

                    elif action["action"] == "continue_reading":
                        game.continue_reading()
                        quiz_ui.update_answers(game)
                        # Mobile browsers may emit a second event for the
                        # same tap after the intro disappears.
                        quiz_ui.reading_answers_enabled_at = (
                            pygame.time.get_ticks() + 400
                        )

                    elif action["action"] == "next":
                        advance_answered_question()

                # Keyboard shortcuts: continue a passage or advance an answered question.
                if (
                    event.type == pygame.KEYDOWN
                    and event.key in (pygame.K_SPACE, pygame.K_RETURN)
                ):
                    if game.reading_intro:
                        game.continue_reading()
                        quiz_ui.update_answers(game)

                    elif game.answer_result is not None:
                        advance_answered_question()

            elif game_state == "results":
                action = results_ui.handle_event(event)

                if action == "replay":
                    play_sound("flip")
                    start_game()
                    timeout_sound_played = False
                    answer_feedback_started = None
                    game_state = "vocabulary_cover"

                elif action == "menu":
                    play_music("Main Menu Theme.ogg")
                    game_state = "menu"

        if game_state == "game":
            game.update(delta_time)

            if game.timed_out and not timeout_sound_played:
                play_sound("miss")
                timeout_sound_played = True
                if answer_feedback_started is None:
                    answer_feedback_started = pygame.time.get_ticks()

            # Auto-advance every answered question, including reading comprehension.
            # The NEXT QUESTION button remains available as a manual override.
            if (
                AUTO_ADVANCE_QUESTIONS
                and game.answer_result is not None
                and answer_feedback_started is not None
                and (pygame.time.get_ticks() - answer_feedback_started)
                    >= AUTO_ADVANCE_DELAY * 1000
            ):
                advance_answered_question()

        if game_state == "menu":
            menu.update()
            menu.draw(screen)

        elif game_state == "vocabulary_cover":
            vocabulary_button_rect = draw_section_cover(VOCABULARY_COVER)

        elif game_state == "reading_cover":
            reading_button_rect = draw_section_cover(READING_COVER)

        elif game_state == "help":
            draw_help()

        elif game_state == "game":
            quiz_ui.update_answers(game)
            quiz_ui.draw(screen, game)

        elif game_state == "results":
            results_ui.draw(screen)

        pygame.display.flip()
        await asyncio.sleep(0)


asyncio.run(main())

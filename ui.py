
import pygame
from pathlib import Path

from settings import SCREEN_WIDTH, SCREEN_HEIGHT


class QuizUI:

    def __init__(self):

        # --------------------------------------------------
        # COLORS
        # --------------------------------------------------

        self.background = (18, 13, 35)
        self.panel = (35, 23, 61)
        self.panel_light = (45, 31, 72)

        self.pink = (255, 125, 190)
        self.cyan = (120, 220, 255)

        self.white = (245, 240, 255)
        self.gray = (180, 170, 195)

        self.green = (120, 230, 160)
        self.red = (255, 110, 130)
        self.yellow = (255, 220, 80)

        self.button_color = (55, 39, 82)
        self.button_hover = (85, 58, 115)

        # --------------------------------------------------
        # FONTS
        # --------------------------------------------------

        base_dir = Path(__file__).parent
        font_path = (
            base_dir
            / "assets"
            / "fonts"
            / "NotoSansCJKjp-Regular.otf"
        )

        self.title_font = pygame.font.Font(
            str(font_path), 34
        )

        self.question_font = pygame.font.Font(
            str(font_path), 27
        )

        self.answer_font = pygame.font.Font(
            str(font_path), 22
        )

        self.info_font = pygame.font.Font(
            str(font_path), 17
        )

        self.small_font = pygame.font.Font(
            str(font_path), 15
        )

        # --------------------------------------------------
        # ANSWER BUTTONS
        # --------------------------------------------------

        self.button_width = 300
        self.button_height = 62

        self.horizontal_spacing = 30
        self.vertical_spacing = 15

        total_width = (
            self.button_width * 2
            + self.horizontal_spacing
        )

        start_x = (
            SCREEN_WIDTH - total_width
        ) // 2

        start_y = 280

        self.answer_buttons = []

        for i in range(4):

            column = i % 2
            row = i // 2

            x = (
                start_x
                + column * (
                    self.button_width
                    + self.horizontal_spacing
                )
            )

            y = (
                start_y
                + row * (
                    self.button_height
                    + self.vertical_spacing
                )
            )

            self.answer_buttons.append({
                "rect": pygame.Rect(
                    x,
                    y,
                    self.button_width,
                    self.button_height
                ),
                "answer": ""
            })

        # --------------------------------------------------
        # NEXT BUTTON
        # --------------------------------------------------

        self.next_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 125,
            525,
            250,
            42
        )

    # --------------------------------------------------
    # TEXT WRAPPING
    # --------------------------------------------------

    def draw_wrapped_text(
        self,
        screen,
        text,
        font,
        color,
        center_x,
        start_y,
        max_width,
        line_spacing=3
    ):
        """
        Wrap text character by character.

        This supports both English and Japanese text.
        """

        lines = []
        current_line = ""

        for character in text:

            if character == "\n":
                lines.append(current_line)
                current_line = ""
                continue

            test_line = current_line + character

            if (
                font.size(test_line)[0] <= max_width
                or not current_line
            ):

                current_line = test_line

            else:

                lines.append(current_line)
                current_line = character

        if current_line:
            lines.append(current_line)

        y = start_y

        for line in lines:

            surface = font.render(
                line,
                True,
                color
            )

            rect = surface.get_rect(
                center=(center_x, y)
            )

            screen.blit(surface, rect)

            y += font.get_linesize() + line_spacing

        return y

    # --------------------------------------------------
    # PANEL
    # --------------------------------------------------

    def draw_panel(self, screen):

        screen.fill(self.background)

        panel_rect = pygame.Rect(
            35,
            25,
            SCREEN_WIDTH - 70,
            SCREEN_HEIGHT - 50
        )

        pygame.draw.rect(
            screen,
            self.panel,
            panel_rect,
            border_radius=22
        )

        pygame.draw.rect(
            screen,
            self.pink,
            panel_rect,
            width=2,
            border_radius=22
        )

        # Decorative details

        pygame.draw.circle(
            screen,
            self.cyan,
            (65, 55),
            3
        )

        pygame.draw.circle(
            screen,
            self.pink,
            (SCREEN_WIDTH - 65, 55),
            3
        )

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def draw_header(self, screen, game):

        title = self.title_font.render(
            "ENGLISH QUIZ",
            True,
            self.pink
        )

        screen.blit(
            title,
            title.get_rect(
                center=(SCREEN_WIDTH // 2, 65)
            )
        )

        info = (
            f"QUESTION {game.question_number}"
            f" / {game.total_questions}"
            f"          SCORE: {game.score}"
        )

        info_surface = self.info_font.render(
            info,
            True,
            self.cyan
        )

        screen.blit(
            info_surface,
            info_surface.get_rect(
                center=(SCREEN_WIDTH // 2, 112)
            )
        )

    # --------------------------------------------------
    # DIFFICULTY INDICATOR
    # --------------------------------------------------

    def draw_difficulty(self, screen, game):

        difficulty = (
            game.current_difficulty or "normal"
        ).upper()

        difficulty_colors = {
            "EASY": self.green,
            "NORMAL": self.yellow,
            "HARD": self.red
        }

        color = difficulty_colors.get(
            difficulty,
            self.cyan
        )

        label = self.info_font.render(
            difficulty,
            True,
            color
        )

        padding_x = 14
        padding_y = 6

        badge_rect = pygame.Rect(
            0,
            0,
            label.get_width() + padding_x * 2,
            label.get_height() + padding_y * 2
        )

        badge_rect.center = (
            SCREEN_WIDTH - 125,
            112
        )

        pygame.draw.rect(
            screen,
            self.panel_light,
            badge_rect,
            border_radius=9
        )

        pygame.draw.rect(
            screen,
            color,
            badge_rect,
            width=2,
            border_radius=9
        )

        screen.blit(
            label,
            label.get_rect(
                center=badge_rect.center
            )
        )

    # --------------------------------------------------
    # PROGRESS BAR
    # --------------------------------------------------

    def draw_progress(self, screen, game):

        x = 100
        y = 140

        width = SCREEN_WIDTH - 200
        height = 10

        background_rect = pygame.Rect(
            x, y, width, height
        )

        pygame.draw.rect(
            screen,
            (65, 48, 85),
            background_rect,
            border_radius=5
        )

        progress_width = int(
            width * (
                game.question_number - 1
            ) / game.total_questions
        )

        if game.finished:
            progress_width = width

        if progress_width > 0:

            pygame.draw.rect(
                screen,
                self.cyan,
                (
                    x,
                    y,
                    progress_width,
                    height
                ),
                border_radius=5
            )

    # --------------------------------------------------
    # TIMER
    # --------------------------------------------------

    def draw_timer(self, screen, game):

        x = 100
        y = 165

        width = SCREEN_WIDTH - 200
        height = 12

        ratio = max(
            0,
            game.time_remaining / game.QUESTION_TIME
        )

        remaining_width = int(
            width * ratio
        )

        if ratio > 0.5:
            color = self.green

        elif ratio > 0.25:
            color = self.yellow

        else:
            color = self.red

        pygame.draw.rect(
            screen,
            (65, 48, 85),
            (x, y, width, height),
            border_radius=6
        )

        if remaining_width > 0:

            pygame.draw.rect(
                screen,
                color,
                (
                    x,
                    y,
                    remaining_width,
                    height
                ),
                border_radius=6
            )

        time_text = self.info_font.render(
            f"{game.time_remaining:.1f}s",
            True,
            color
        )

        screen.blit(
            time_text,
            time_text.get_rect(
                center=(SCREEN_WIDTH // 2, 195)
            )
        )

    # --------------------------------------------------
    # COMBO
    # --------------------------------------------------

    def draw_combo(self, screen, game):

        combo_text = self.info_font.render(
            f"COMBO: {game.streak}",
            True,
            self.yellow
        )

        multiplier_text = self.info_font.render(
            f"x{game.current_multiplier}",
            True,
            self.pink
        )

        screen.blit(
            combo_text,
            (90, 225)
        )

        screen.blit(
            multiplier_text,
            (SCREEN_WIDTH - 145, 225)
        )

    # --------------------------------------------------
    # QUESTION
    # --------------------------------------------------

    def draw_question(self, screen, game):

        self.draw_wrapped_text(
            screen,
            game.question,
            self.question_font,
            self.white,
            SCREEN_WIDTH // 2,
            250,
            SCREEN_WIDTH - 150
        )

    # --------------------------------------------------
    # ANSWER BUTTONS
    # --------------------------------------------------

    def draw_answers(self, screen, game):

        mouse_pos = pygame.mouse.get_pos()

        for button in self.answer_buttons:

            rect = button["rect"]
            answer = button["answer"]

            color = self.button_color
            border_color = self.pink

            if game.answer_result is not None:

                if answer == game.correct_answer:

                    border_color = self.green

                elif answer == game.selected_answer:

                    border_color = self.red

            elif rect.collidepoint(mouse_pos):

                color = self.button_hover
                border_color = self.cyan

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

            text = self.answer_font.render(
                answer,
                True,
                self.white
            )

            screen.blit(
                text,
                text.get_rect(
                    center=rect.center
                )
            )

    # --------------------------------------------------
    # RESULT AND EXPLANATION
    # --------------------------------------------------

    def draw_result(self, screen, game):

        if game.answer_result is None:
            return

        if game.answer_result:

            message = "CORRECT!"
            color = self.green

        elif game.timed_out:

            message = "TIME'S UP!"
            color = self.red

        else:

            message = "INCORRECT!"
            color = self.red

        result = self.answer_font.render(
            message,
            True,
            color
        )

        screen.blit(
            result,
            result.get_rect(
                center=(SCREEN_WIDTH // 2, 450)
            )
        )

        if game.answer_result:

            points_text = (
                f"+{game.last_points} POINTS"
                f"   x{game.last_multiplier}"
            )

            points_surface = self.info_font.render(
                points_text,
                True,
                self.yellow
            )

            screen.blit(
                points_surface,
                points_surface.get_rect(
                    center=(SCREEN_WIDTH // 2, 475)
                )
            )

        else:

            correct_text = self.small_font.render(
                f"Correct answer: {game.correct_answer}",
                True,
                self.white
            )

            screen.blit(
                correct_text,
                correct_text.get_rect(
                    center=(SCREEN_WIDTH // 2, 475)
                )
            )

        self.draw_wrapped_text(
            screen,
            game.explanation,
            self.small_font,
            self.white,
            SCREEN_WIDTH // 2,
            505,
            SCREEN_WIDTH - 180
        )

    # --------------------------------------------------
    # NEXT BUTTON
    # --------------------------------------------------

    def draw_next_button(self, screen, game):

        if game.answer_result is None:
            return

        if game.finished:
            label = "VIEW RESULTS"
        else:
            label = "NEXT QUESTION"

        mouse_pos = pygame.mouse.get_pos()

        hovered = self.next_button.collidepoint(
            mouse_pos
        )

        color = (
            self.button_hover
            if hovered
            else self.button_color
        )

        border = (
            self.cyan
            if hovered
            else self.pink
        )

        pygame.draw.rect(
            screen,
            color,
            self.next_button,
            border_radius=10
        )

        pygame.draw.rect(
            screen,
            border,
            self.next_button,
            width=2,
            border_radius=10
        )

        text = self.answer_font.render(
            label,
            True,
            self.white
        )

        screen.blit(
            text,
            text.get_rect(
                center=self.next_button.center
            )
        )

    # --------------------------------------------------
    # MAIN DRAW
    # --------------------------------------------------

    def draw(self, screen, game):

        if game.finished:
            return

        self.draw_panel(screen)
        self.draw_header(screen, game)
        self.draw_difficulty(screen, game)
        self.draw_progress(screen, game)
        self.draw_timer(screen, game)
        self.draw_combo(screen, game)
        self.draw_question(screen, game)
        self.draw_answers(screen, game)
        self.draw_result(screen, game)
        self.draw_next_button(screen, game)

    # --------------------------------------------------
    # INPUT
    # --------------------------------------------------

    def handle_event(self, event, game):

        if event.type != pygame.MOUSEBUTTONDOWN:
            return None

        if event.button != 1:
            return None

        if game.finished:
            return None

        # Answer selection

        if game.answer_result is None:

            for button in self.answer_buttons:

                if button["rect"].collidepoint(event.pos):

                    return {
                        "action": "answer",
                        "answer": button["answer"]
                    }

        # Next question

        else:

            if self.next_button.collidepoint(event.pos):

                return {
                    "action": "next"
                }

        return None

    # --------------------------------------------------
    # UPDATE BUTTON ANSWERS
    # --------------------------------------------------

    def update_answers(self, game):

        for i, button in enumerate(
            self.answer_buttons
        ):

            if i < len(game.answers):

                button["answer"] = game.answers[i]

            else:

                button["answer"] = ""

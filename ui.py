import pygame
import random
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

        self.pink = (230, 105, 145)
        self.cyan = (120, 220, 255)
        self.gold = (210, 175, 95)

        self.white = (245, 240, 225)
        self.gray = (180, 170, 195)

        self.green = (120, 220, 160)
        self.red = (230, 100, 115)
        self.yellow = (235, 200, 110)

        self.button_color = (35, 25, 53)
        self.button_hover = (65, 43, 76)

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
        self.font_path = str(font_path)

        self.title_font = pygame.font.Font(str(font_path), 34)
        self.question_font = pygame.font.Font(str(font_path), 27)
        self.answer_font = pygame.font.Font(str(font_path), 22)
        self.info_font = pygame.font.Font(str(font_path), 17)
        self.small_font = pygame.font.Font(str(font_path), 15)
        self.brand_font = pygame.font.Font(str(font_path), 13)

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

        start_x = (SCREEN_WIDTH - total_width) // 2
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

        # Reading passage Continue button
        self.reading_continue_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 125,
            SCREEN_HEIGHT - 78,
            250,
            42
        )

        # --------------------------------------------------
        # READING SCROLL
        # --------------------------------------------------

        self.reading_scroll = 0
        self.reading_scroll_speed = 35
        self.current_reading_title = None

        # Touch dragging support for Android / Pygbag.
        self.reading_touch_active = False
        self.reading_touch_last_y = 0
        self.reading_suppressed_finger_id = None
        # Ignore the residual release/click from the START QUESTIONS tap.
        self.reading_answers_enabled_at = 0

        # Confetti particles shown after a correct answer.
        self.confetti_particles = []
        self.miss_particles = []
        self.miss_effect_age = 0
        self.reading_image_path = None
        self.reading_image = None
        self.reading_scaled_image = None
        self.answer_font_cache = {}
        self.reading_answer_buttons = []

        # Visual-novel layout: keep the artwork in a LANDSCAPE frame.
        # Both panels use a shared top edge and leave room for the quiz below.
        artwork_x = 62
        artwork_y = 150
        artwork_width = int(SCREEN_WIDTH * 0.43)
        artwork_height = int(SCREEN_HEIGHT * 0.34)
        self.reading_image_rect = pygame.Rect(
            artwork_x, artwork_y, artwork_width, artwork_height
        )

        right_x = int(SCREEN_WIDTH * 0.52)
        right_width = SCREEN_WIDTH - right_x - 62
        self.reading_viewport = pygame.Rect(
            right_x, artwork_y, right_width, artwork_height
        )
        # Reading quiz controls use the FULL lower width, not just the
        # narrow right-hand column. This prevents clipping and gives answers
        # enough room to breathe.
        quiz_margin = 90
        quiz_width = SCREEN_WIDTH - quiz_margin * 2
        question_y = self.reading_viewport.bottom + 14
        self.reading_question_rect = pygame.Rect(
            quiz_margin,
            question_y,
            quiz_width,
            62
        )

        answer_gap = 16
        answer_width = (quiz_width - answer_gap) // 2
        answer_height = 58
        answer_y = self.reading_question_rect.bottom + 12
        answer_row_gap = 10

        self.reading_next_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 100,
            SCREEN_HEIGHT - 48,
            200,
            36
        )

        for i in range(4):
            col = i % 2
            row = i // 2
            self.reading_answer_buttons.append({
                "rect": pygame.Rect(
                    quiz_margin + col * (answer_width + answer_gap),
                    answer_y + row * (answer_height + answer_row_gap),
                    answer_width,
                    answer_height
                ),
                "answer": ""
            })

    # --------------------------------------------------
    # DECORATIVE DIAMOND
    # --------------------------------------------------

    def draw_diamond(self, screen, x, y, size=4):

        points = [
            (x, y - size),
            (x + size, y),
            (x, y + size),
            (x - size, y)
        ]

        pygame.draw.polygon(screen, self.gold, points)

    # --------------------------------------------------
    # BACKGROUND
    # --------------------------------------------------

    def draw_panel(self, screen):

        screen.fill(self.background)

        center_rect = pygame.Rect(
            75,
            40,
            SCREEN_WIDTH - 150,
            SCREEN_HEIGHT - 80
        )

        pygame.draw.rect(
            screen,
            (22, 16, 39),
            center_rect
        )

        pygame.draw.line(
            screen,
            (115, 45, 65),
            (62, 55),
            (62, SCREEN_HEIGHT - 55),
            2
        )

        pygame.draw.line(
            screen,
            self.gold,
            (69, 55),
            (69, SCREEN_HEIGHT - 55),
            1
        )

        pygame.draw.line(
            screen,
            (115, 45, 65),
            (SCREEN_WIDTH - 62, 55),
            (SCREEN_WIDTH - 62, SCREEN_HEIGHT - 55),
            2
        )

        pygame.draw.line(
            screen,
            self.gold,
            (SCREEN_WIDTH - 69, 55),
            (SCREEN_WIDTH - 69, SCREEN_HEIGHT - 55),
            1
        )

        self.draw_diamond(screen, 125, 85, 4)
        self.draw_diamond(screen, SCREEN_WIDTH - 125, 85, 4)
        self.draw_diamond(screen, 125, 515, 3)
        self.draw_diamond(screen, SCREEN_WIDTH - 125, 515, 3)

        self.draw_diamond(
            screen,
            SCREEN_WIDTH // 2,
            SCREEN_HEIGHT - 35,
            3
        )

        circle_surface = pygame.Surface(
            (330, 330),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            circle_surface,
            (115, 40, 60, 24),
            (165, 165),
            145
        )

        pygame.draw.circle(
            circle_surface,
            (145, 65, 80, 65),
            (165, 165),
            145,
            2
        )

        pygame.draw.circle(
            circle_surface,
            (145, 65, 80, 45),
            (165, 165),
            133,
            1
        )

        screen.blit(
            circle_surface,
            (
                SCREEN_WIDTH // 2 - 165,
                215
            )
        )

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def draw_header(self, screen, game):

        brand = self.brand_font.render(
            "幻想郷  •  GENSOKYO",
            True,
            self.gold
        )

        screen.blit(
            brand,
            brand.get_rect(
                center=(SCREEN_WIDTH // 2, 52)
            )
        )

        title = self.title_font.render(
            "ENGLISH QUIZ",
            True,
            self.white
        )

        screen.blit(
            title,
            title.get_rect(
                center=(SCREEN_WIDTH // 2, 91)
            )
        )

        pygame.draw.line(
            screen,
            self.gold,
            (SCREEN_WIDTH // 2 - 150, 120),
            (SCREEN_WIDTH // 2 + 150, 120),
            2
        )

        pygame.draw.circle(
            screen,
            self.pink,
            (SCREEN_WIDTH // 2, 120),
            4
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
                center=(SCREEN_WIDTH // 2, 145)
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
            145
        )

        pygame.draw.rect(
            screen,
            self.panel_light,
            badge_rect,
            border_radius=5
        )

        pygame.draw.rect(
            screen,
            color,
            badge_rect,
            width=1,
            border_radius=5
        )

        screen.blit(
            label,
            label.get_rect(center=badge_rect.center)
        )

    # --------------------------------------------------
    # PROGRESS BAR
    # --------------------------------------------------

    def draw_progress(self, screen, game):

        x = 100
        y = 170

        width = SCREEN_WIDTH - 200
        height = 7

        pygame.draw.rect(
            screen,
            (65, 48, 75),
            (x, y, width, height),
            border_radius=3
        )

        progress_width = int(
            width
            * (game.question_number - 1)
            / game.total_questions
        )

        if game.finished:
            progress_width = width

        if progress_width > 0:
            pygame.draw.rect(
                screen,
                self.gold,
                (x, y, progress_width, height),
                border_radius=3
            )

    # --------------------------------------------------
    # TIMER
    # --------------------------------------------------

    def draw_timer(self, screen, game):

        x = 100
        y = 188

        width = SCREEN_WIDTH - 200
        height = 9

        ratio = max(
            0,
            game.time_remaining / game.QUESTION_TIME
        )

        remaining_width = int(width * ratio)

        if ratio > 0.5:
            color = self.green
        elif ratio > 0.25:
            color = self.yellow
        else:
            color = self.red

        pygame.draw.rect(
            screen,
            (65, 48, 75),
            (x, y, width, height),
            border_radius=4
        )

        if remaining_width > 0:
            pygame.draw.rect(
                screen,
                color,
                (x, y, remaining_width, height),
                border_radius=4
            )

        time_text = self.info_font.render(
            f"{game.time_remaining:.1f}s",
            True,
            color
        )

        screen.blit(
            time_text,
            time_text.get_rect(
                center=(SCREEN_WIDTH // 2, 215)
            )
        )

    # --------------------------------------------------
    # COMBO
    # --------------------------------------------------

    def draw_combo(self, screen, game):

        combo_text = self.info_font.render(
            f"COMBO: {game.streak}",
            True,
            self.gold
        )

        multiplier_text = self.info_font.render(
            f"x{game.current_multiplier}",
            True,
            self.pink
        )

        screen.blit(combo_text, (90, 235))
        screen.blit(
            multiplier_text,
            (SCREEN_WIDTH - 145, 235)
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
    # QUESTION
    # --------------------------------------------------

    def draw_question(self, screen, game):

        self.draw_wrapped_text(
            screen,
            game.question,
            self.question_font,
            self.white,
            SCREEN_WIDTH // 2,
            260,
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
            border_color = (145, 75, 100)

            if game.answer_result is not None:

                if answer == game.correct_answer:
                    border_color = self.green
                elif answer == game.selected_answer:
                    border_color = self.red

            elif rect.collidepoint(mouse_pos):
                color = self.button_hover
                border_color = self.gold

            pygame.draw.rect(
                screen,
                color,
                rect,
                border_radius=8
            )

            pygame.draw.rect(
                screen,
                border_color,
                rect,
                width=2,
                border_radius=8
            )

            pygame.draw.line(
                screen,
                self.gold,
                (rect.left + 10, rect.top + 9),
                (rect.left + 22, rect.top + 9),
                1
            )

            pygame.draw.line(
                screen,
                self.gold,
                (rect.right - 22, rect.bottom - 9),
                (rect.right - 10, rect.bottom - 9),
                1
            )

            # Wrap long answers and reduce the font slightly when needed.
            if answer:
                max_text_width = rect.width - 36
                max_text_height = rect.height - 16

                chosen_font = self.answer_font
                chosen_lines = []

                for font_size in range(22, 14, -1):

                    if font_size not in self.answer_font_cache:
                        self.answer_font_cache[font_size] = pygame.font.Font(
                            self.font_path,
                            font_size
                        )
                    candidate_font = self.answer_font_cache[font_size]

                    lines = []
                    current_line = ""

                    for word in answer.split():

                        test_line = (
                            current_line + " " + word
                            if current_line else word
                        )

                        if candidate_font.size(test_line)[0] <= max_text_width:
                            current_line = test_line
                        else:
                            if current_line:
                                lines.append(current_line)

                            # Split exceptionally long words safely.
                            if candidate_font.size(word)[0] > max_text_width:
                                part = ""

                                for char in word:
                                    if candidate_font.size(part + char)[0] > max_text_width:
                                        if part:
                                            lines.append(part)
                                        part = char
                                    else:
                                        part += char

                                current_line = part
                            else:
                                current_line = word

                    if current_line:
                        lines.append(current_line)

                    line_height = candidate_font.get_linesize()
                    total_height = len(lines) * line_height

                    chosen_font = candidate_font
                    chosen_lines = lines

                    if total_height <= max_text_height:
                        break

                line_height = chosen_font.get_linesize()
                total_height = len(chosen_lines) * line_height
                text_y = rect.centery - total_height // 2

                for line in chosen_lines:

                    text_surface = chosen_font.render(
                        line,
                        True,
                        self.white
                    )

                    text_rect = text_surface.get_rect(
                        center=(rect.centerx, text_y + line_height // 2)
                    )

                    screen.blit(text_surface, text_rect)
                    text_y += line_height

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

        hovered = self.next_button.collidepoint(mouse_pos)

        color = (
            self.button_hover
            if hovered
            else self.button_color
        )

        border = (
            self.gold
            if hovered
            else self.pink
        )

        pygame.draw.rect(
            screen,
            color,
            self.next_button,
            border_radius=6
        )

        pygame.draw.rect(
            screen,
            border,
            self.next_button,
            width=2,
            border_radius=6
        )

        text = self.answer_font.render(
            label,
            True,
            self.white
        )

        screen.blit(
            text,
            text.get_rect(center=self.next_button.center)
        )

    # --------------------------------------------------
    # READING TEXT WRAPPING AND SCROLL
    # --------------------------------------------------

    def wrap_reading_text(self, text, font, max_width):

        lines = []

        for paragraph in text.split("\n"):

            if not paragraph.strip():
                lines.append("")
                continue

            words = paragraph.split()
            current_line = ""

            for word in words:

                test_line = (
                    current_line + " " + word
                    if current_line else word
                )

                if font.size(test_line)[0] <= max_width:
                    current_line = test_line
                else:

                    if current_line:
                        lines.append(current_line)

                    # Handle an unusually long word without overflowing.
                    if font.size(word)[0] > max_width:

                        part = ""

                        for char in word:

                            if font.size(part + char)[0] > max_width:
                                if part:
                                    lines.append(part)
                                part = char
                            else:
                                part += char

                        current_line = part

                    else:
                        current_line = word

            if current_line:
                lines.append(current_line)

            lines.append("")

        if lines and lines[-1] == "":
            lines.pop()

        return lines

    def get_reading_max_scroll(self, game):

        viewport = self.reading_viewport

        lines = self.wrap_reading_text(
            game.passage_text,
            self.info_font,
            viewport.width - 45
        )

        line_height = self.info_font.get_linesize() + 9
        content_height = len(lines) * line_height

        return max(
            0,
            content_height - viewport.height + 20
        )

    # --------------------------------------------------
    # READING VISUAL NOVEL SCREEN
    # --------------------------------------------------

    def load_reading_image(self, game):

        image_path = game.passage_image
        if not image_path:
            self.reading_image = None
            self.reading_image_path = None
            return

        if image_path == self.reading_image_path and self.reading_image is not None:
            return

        self.reading_image_path = image_path
        full_path = Path(__file__).parent / image_path

        try:
            self.reading_image = pygame.image.load(str(full_path)).convert()
            self.reading_scaled_image = None
        except (pygame.error, OSError):
            self.reading_image = None
            self.reading_scaled_image = None

    def draw_reading_artwork(self, screen, game):

        rect = self.reading_image_rect
        self.load_reading_image(game)

        # Artwork frame and dark backing.
        pygame.draw.rect(
            screen, (30, 20, 47), rect, border_radius=12
        )

        if self.reading_image is not None:
            # CONTAIN, never crop: preserve the complete landscape illustration.
            image = self.reading_image
            source_width, source_height = image.get_size()
            scale = min(
                rect.width / source_width,
                rect.height / source_height
            )
            draw_width = max(1, int(source_width * scale))
            draw_height = max(1, int(source_height * scale))
            if (
                self.reading_scaled_image is None
                or self.reading_scaled_image.get_size() != (draw_width, draw_height)
            ):
                self.reading_scaled_image = pygame.transform.smoothscale(
                    image, (draw_width, draw_height)
                )
            image = self.reading_scaled_image
            image_rect = image.get_rect(center=rect.center)
            screen.blit(image, image_rect)
        else:
            placeholder = self.title_font.render(
                game.passage_character or "Touhou", True, self.gray
            )
            screen.blit(
                placeholder,
                placeholder.get_rect(center=rect.center)
            )

        # Elegant frame over the illustration.
        pygame.draw.rect(
            screen, self.gold, rect, width=2, border_radius=12
        )

        name_panel = pygame.Rect(
            rect.left + 12,
            rect.bottom - 58,
            rect.width - 24,
            42
        )
        overlay = pygame.Surface(name_panel.size, pygame.SRCALPHA)
        overlay.fill((18, 13, 35, 205))
        screen.blit(overlay, name_panel.topleft)
        pygame.draw.rect(
            screen, self.pink, name_panel, width=1, border_radius=6
        )

        name = self.info_font.render(
            game.passage_character or "",
            True,
            self.white
        )
        screen.blit(name, name.get_rect(center=name_panel.center))

    def draw_reading_text_panel(self, screen, game):

        viewport = self.reading_viewport
        pygame.draw.rect(
            screen, (29, 20, 48), viewport, border_radius=10
        )
        pygame.draw.rect(
            screen, (135, 75, 105), viewport,
            width=2, border_radius=10
        )

        inner_width = viewport.width - 48
        lines = self.wrap_reading_text(
            game.passage_text or "",
            self.info_font,
            inner_width
        )
        line_height = self.info_font.get_linesize() + 8
        content_height = len(lines) * line_height
        max_scroll = max(0, content_height - viewport.height + 38)
        self.reading_scroll = max(0, min(self.reading_scroll, max_scroll))

        old_clip = screen.get_clip()
        screen.set_clip(viewport.inflate(-12, -10))

        y = viewport.top + 20 - self.reading_scroll
        for line in lines:
            if line:
                surface = self.info_font.render(
                    line, True, self.white
                )
                screen.blit(surface, (viewport.left + 22, y))
            y += line_height

        screen.set_clip(old_clip)

        # Scrollbar.
        track = pygame.Rect(
            viewport.right - 14,
            viewport.top + 12,
            5,
            viewport.height - 24
        )
        pygame.draw.rect(
            screen, (65, 48, 75), track, border_radius=3
        )

        if max_scroll > 0:
            thumb_height = max(
                28,
                int(track.height * viewport.height / content_height)
            )
            thumb_y = track.top + int(
                (track.height - thumb_height)
                * self.reading_scroll / max_scroll
            )
            pygame.draw.rect(
                screen,
                self.gold,
                (track.left, thumb_y, track.width, thumb_height),
                border_radius=3
            )

    def draw_reading_button(self, screen, rect, label):

        hovered = rect.collidepoint(pygame.mouse.get_pos())
        fill = self.button_hover if hovered else self.button_color
        border = self.gold if hovered else self.pink

        pygame.draw.rect(screen, fill, rect, border_radius=8)
        pygame.draw.rect(
            screen, border, rect, width=2, border_radius=8
        )

        text = self.answer_font.render(label, True, self.white)
        screen.blit(text, text.get_rect(center=rect.center))

    def draw_reading_answers(self, screen, game):

        mouse_pos = pygame.mouse.get_pos()

        for button in self.reading_answer_buttons:
            rect = button["rect"]
            answer = button["answer"]

            fill = self.button_color
            border = (145, 75, 100)

            if game.answer_result is not None:
                if answer == game.correct_answer:
                    border = self.green
                elif answer == game.selected_answer:
                    border = self.red
            elif rect.collidepoint(mouse_pos):
                fill = self.button_hover
                border = self.gold

            pygame.draw.rect(screen, fill, rect, border_radius=8)
            pygame.draw.rect(
                screen, border, rect, width=2, border_radius=8
            )

            # Word-wrap the answer to keep every character inside its card.
            font = self.answer_font
            lines = []
            for size in range(22, 14, -1):
                if size not in self.answer_font_cache:
                    self.answer_font_cache[size] = pygame.font.Font(
                        self.font_path,
                        size
                    )
                candidate = self.answer_font_cache[size]
                candidate_lines = []
                current = ""
                for word in answer.split():
                    test = f"{current} {word}" if current else word
                    if candidate.size(test)[0] <= rect.width - 30:
                        current = test
                    else:
                        if current:
                            candidate_lines.append(current)
                        current = word
                if current:
                    candidate_lines.append(current)
                font = candidate
                lines = candidate_lines
                if len(lines) * font.get_linesize() <= rect.height - 12:
                    break

            line_height = font.get_linesize()
            y = rect.centery - (len(lines) * line_height) // 2
            for line in lines:
                surface = font.render(line, True, self.white)
                screen.blit(
                    surface,
                    surface.get_rect(center=(rect.centerx, y + line_height // 2))
                )
                y += line_height

    def draw_reading_quiz_panel(self, screen, game):

        question_rect = self.reading_question_rect
        pygame.draw.rect(
            screen, (38, 26, 58), question_rect, border_radius=8
        )
        pygame.draw.rect(
            screen, self.gold, question_rect,
            width=1, border_radius=8
        )

        self.draw_wrapped_text(
            screen,
            game.question,
            self.question_font,
            self.white,
            question_rect.centerx,
            question_rect.centery,
            question_rect.width - 28,
            line_spacing=1
        )

        if game.answer_result is None:
            self.draw_reading_answers(screen, game)
        else:
            if game.answer_result:
                message = f"CORRECT!  +{game.last_points} POINTS"
                color = self.green
            elif game.timed_out:
                message = "TIME'S UP!"
                color = self.red
            else:
                message = f"INCORRECT!  Answer: {game.correct_answer}"
                color = self.red

            feedback = self.answer_font.render(message, True, color)
            feedback_rect = feedback.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 82)
            )
            screen.blit(feedback, feedback_rect)
            self.draw_reading_button(
                screen,
                self.reading_next_button,
                "NEXT QUESTION"
            )

    def draw_reading_intro(self, screen, game):
        """Show the visual-novel reading page before its first question."""

        self.draw_reading_scene(screen, game, show_question=False)
        button = pygame.Rect(
            SCREEN_WIDTH // 2 - 125,
            SCREEN_HEIGHT - 68,
            250,
            42
        )
        self.reading_continue_button = button
        self.draw_reading_button(screen, button, "START QUESTIONS")

    def draw_reading_scene(self, screen, game, show_question=True):

        if self.current_reading_title != game.passage_title:
            self.current_reading_title = game.passage_title
            self.reading_scroll = 0

        self.draw_panel(screen)

        brand = self.brand_font.render(
            "READING COMPREHENSION", True, self.gold
        )
        screen.blit(
            brand,
            brand.get_rect(center=(SCREEN_WIDTH // 2, 38))
        )

        title = self.title_font.render(
            game.passage_title or "Reading", True, self.white
        )
        # Fit long passage titles to the available screen width.
        if title.get_width() > SCREEN_WIDTH - 120:
            title = pygame.transform.smoothscale(
                title,
                (SCREEN_WIDTH - 120, title.get_height())
            )
        screen.blit(
            title,
            title.get_rect(center=(SCREEN_WIDTH // 2, 78))
        )

        self.draw_reading_artwork(screen, game)
        self.draw_reading_text_panel(screen, game)

        if show_question:
            self.draw_reading_quiz_panel(screen, game)

            # Compact timer and progress details in the top-right corner.
            status = self.small_font.render(
                f"Q {game.question_number}/{game.total_questions}   "
                f"{game.time_remaining:.1f}s   SCORE {game.score}",
                True,
                self.cyan
            )
            screen.blit(
                status,
                status.get_rect(
                    center=(SCREEN_WIDTH // 2, 119)
                )
            )
        else:
            hint = self.small_font.render(
                "SCROLL TO READ THE STORY", True, self.gray
            )
            screen.blit(
                hint,
                hint.get_rect(
                    midbottom=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 82)
                )
            )

    # --------------------------------------------------
    # MAIN DRAW
    # --------------------------------------------------

    def start_confetti(self):
        """Create a short celebratory confetti burst."""
        colors = [
            self.pink, self.cyan, self.gold, self.green,
            (190, 145, 255), (255, 225, 130), (255, 255, 255)
        ]
        self.confetti_particles = []
        origin_x = SCREEN_WIDTH // 2
        origin_y = SCREEN_HEIGHT // 2

        for _ in range(48):
            self.confetti_particles.append({
                "x": float(origin_x + random.randint(-90, 90)),
                "y": float(origin_y + random.randint(-45, 45)),
                "vx": random.uniform(-5.5, 5.5),
                "vy": random.uniform(-9.0, -2.5),
                "gravity": random.uniform(0.16, 0.27),
                "size": random.randint(4, 8),
                "angle": random.uniform(0, 360),
                "spin": random.uniform(-12, 12),
                "life": random.randint(48, 78),
                "color": random.choice(colors),
            })

    def start_miss_effect(self):
        """Create a brief red impact burst when an answer is incorrect."""
        self.miss_particles = []
        self.miss_effect_age = 0
        origin_x = SCREEN_WIDTH // 2
        origin_y = SCREEN_HEIGHT // 2
        colors = [self.red, (255, 145, 105), (255, 205, 120), (190, 75, 110)]

        for _ in range(34):
            angle = random.uniform(0, 6.28318)
            speed = random.uniform(2.0, 7.0)
            self.miss_particles.append({
                "x": float(origin_x),
                "y": float(origin_y),
                "vx": __import__("math").cos(angle) * speed,
                "vy": __import__("math").sin(angle) * speed,
                "gravity": 0.12,
                "life": random.randint(22, 38),
                "size": random.randint(2, 5),
                "color": random.choice(colors),
            })

    def draw_miss_effect(self, screen):
        """Draw a quick impact ring and red/orange sparks."""
        if not self.miss_particles:
            return

        self.miss_effect_age += 1
        age = self.miss_effect_age
        if age < 18:
            radius = 12 + age * 5
            alpha = max(0, 220 - age * 12)
            ring = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.circle(
                ring, (255, 105, 125, alpha),
                (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2), radius, 3
            )
            screen.blit(ring, (0, 0))

        alive = []
        for particle in self.miss_particles:
            particle["x"] += particle["vx"]
            particle["y"] += particle["vy"]
            particle["vy"] += particle["gravity"]
            particle["life"] -= 1
            if particle["life"] <= 0:
                continue

            size = particle["size"]
            x, y = int(particle["x"]), int(particle["y"])
            pygame.draw.line(
                screen, particle["color"],
                (x, y), (x - int(particle["vx"] * 1.8), y - int(particle["vy"] * 1.8)),
                max(1, size // 2)
            )
            alive.append(particle)

        self.miss_particles = alive

    def draw_confetti(self, screen):
        """Update and draw confetti; called once per rendered frame."""
        if not self.confetti_particles:
            return

        alive = []
        for particle in self.confetti_particles:
            particle["x"] += particle["vx"]
            particle["y"] += particle["vy"]
            particle["vy"] += particle["gravity"]
            particle["angle"] += particle["spin"]
            particle["life"] -= 1

            if particle["life"] <= 0 or particle["y"] > SCREEN_HEIGHT + 20:
                continue

            # A few small rectangles avoid per-particle surface and rotation costs
            # on WebAssembly/mobile browsers.
            size = particle["size"]
            pygame.draw.rect(
                screen,
                particle["color"],
                (
                    int(particle["x"]) - size,
                    int(particle["y"]) - size // 2,
                    size * 2,
                    size
                )
            )
            alive.append(particle)

        self.confetti_particles = alive

    def draw(self, screen, game):

        if game.finished:
            return

        if game.is_reading:
            if game.reading_intro:
                self.draw_reading_intro(screen, game)
            else:
                self.draw_reading_scene(screen, game, show_question=True)
            self.draw_confetti(screen)
            self.draw_miss_effect(screen)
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
        self.draw_confetti(screen)
        self.draw_miss_effect(screen)

    # --------------------------------------------------
    # INPUT
    # --------------------------------------------------

    def handle_event(self, event, game):

        if game.finished:
            return None

        if game.is_reading:

            # Desktop mouse wheel.
            if event.type == pygame.MOUSEWHEEL:
                mouse_pos = pygame.mouse.get_pos()

                if self.reading_viewport.collidepoint(mouse_pos):
                    max_scroll = self.get_reading_max_scroll(game)
                    self.reading_scroll -= (
                        event.y * self.reading_scroll_speed
                    )
                    self.reading_scroll = max(
                        0, min(max_scroll, self.reading_scroll)
                    )
                return None

            # Android / Pygbag touch scrolling.
            # Finger positions are normalized from 0.0 to 1.0.
            if event.type == pygame.FINGERDOWN:
                touch_pos = (
                    int(event.x * SCREEN_WIDTH),
                    int(event.y * SCREEN_HEIGHT)
                )

                if (
                    game.reading_intro
                    and self.reading_continue_button.collidepoint(touch_pos)
                ):
                    self.reading_suppressed_finger_id = event.finger_id
                    return {"action": "continue_reading"}

                if self.reading_viewport.collidepoint(touch_pos):
                    self.reading_touch_active = True
                    self.reading_touch_last_y = touch_pos[1]

                return None

            if event.type == pygame.FINGERMOTION:
                if self.reading_touch_active:
                    touch_y = int(event.y * SCREEN_HEIGHT)
                    delta_y = touch_y - self.reading_touch_last_y
                    max_scroll = self.get_reading_max_scroll(game)

                    # Moving the finger up scrolls down through the passage.
                    self.reading_scroll -= delta_y
                    self.reading_scroll = max(
                        0, min(max_scroll, self.reading_scroll)
                    )
                    self.reading_touch_last_y = touch_y

                return None

            if event.type == pygame.FINGERUP:
                self.reading_touch_active = False
                if event.finger_id == self.reading_suppressed_finger_id:
                    self.reading_suppressed_finger_id = None
                    return None

                touch_pos = (
                    int(event.x * SCREEN_WIDTH),
                    int(event.y * SCREEN_HEIGHT),
                )
                # Treat a tap as a click. A drag will simply miss the
                # button, while taps work on iOS where no mouse event may
                # be synthesized.
                if game.reading_intro:
                    if self.reading_continue_button.collidepoint(touch_pos):
                        return {"action": "continue_reading"}
                elif game.answer_result is None:
                    if pygame.time.get_ticks() < self.reading_answers_enabled_at:
                        return None
                    for button in self.reading_answer_buttons:
                        if button["rect"].collidepoint(touch_pos):
                            return {"action": "answer", "answer": button["answer"]}
                elif self.reading_next_button.collidepoint(touch_pos):
                    return {"action": "next"}
                return None

            # Mouse clicks (desktop and Pygbag mouse emulation).
            if event.type != pygame.MOUSEBUTTONUP:
                return None

            if game.reading_intro:
                if self.reading_continue_button.collidepoint(event.pos):
                    return {"action": "continue_reading"}
                return None

            if game.answer_result is None:
                if pygame.time.get_ticks() < self.reading_answers_enabled_at:
                    return None
                for button in self.reading_answer_buttons:
                    if button["rect"].collidepoint(event.pos):
                        return {
                            "action": "answer",
                            "answer": button["answer"]
                        }
            else:
                if self.reading_next_button.collidepoint(event.pos):
                    return {"action": "next"}

            return None

        if event.type == pygame.FINGERDOWN:
            event_pos = (int(event.x * SCREEN_WIDTH), int(event.y * SCREEN_HEIGHT))
        elif event.type == pygame.MOUSEBUTTONUP:
            event_pos = event.pos
        else:
            return None

        if game.answer_result is None:
            for button in self.answer_buttons:
                if button["rect"].collidepoint(event_pos):
                    return {
                        "action": "answer",
                        "answer": button["answer"]
                    }
        else:
            if self.next_button.collidepoint(event_pos):
                return {"action": "next"}

        return None

    def update_answers(self, game):

        for buttons in (self.answer_buttons, self.reading_answer_buttons):
            for i, button in enumerate(buttons):
                if i < len(game.answers):
                    button["answer"] = game.answers[i]
                else:
                    button["answer"] = ""


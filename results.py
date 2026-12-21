
import pygame
from pathlib import Path

from settings import SCREEN_WIDTH, SCREEN_HEIGHT


class ResultsScreen:

    ANIMATION_DURATION = 2.6

    def __init__(self):

        # --------------------------------------------------
        # COLORS
        # --------------------------------------------------

        self.background = (18, 13, 35)
        self.panel = (35, 23, 61)
        self.panel_light = (48, 30, 65)

        self.pink = (255, 125, 190)
        self.red = (220, 85, 110)
        self.gold = (235, 195, 105)

        self.white = (245, 240, 255)
        self.gray = (180, 170, 195)

        self.green = (120, 230, 160)
        self.cyan = (120, 220, 255)

        # --------------------------------------------------
        # PATHS AND FONTS
        # --------------------------------------------------

        base_dir = Path(__file__).parent

        font_path = (
            base_dir
            / "assets"
            / "fonts"
            / "NotoSansCJKjp-Regular.otf"
        )

        self.title_font = pygame.font.Font(
            str(font_path), 30
        )

        self.rank_font = pygame.font.Font(
            str(font_path), 76
        )

        self.score_font = pygame.font.Font(
            str(font_path), 27
        )

        self.info_font = pygame.font.Font(
            str(font_path), 17
        )

        self.small_font = pygame.font.Font(
            str(font_path), 14
        )

        self.button_font = pygame.font.Font(
            str(font_path), 16
        )

        # --------------------------------------------------
        # CHARACTER IMAGE
        # --------------------------------------------------

        image_path = (
            base_dir
            / "assets"
            / "images"
            / "results.png"
        )

        self.character = None

        try:

            image = pygame.image.load(
                str(image_path)
            ).convert_alpha()

            max_width = 350
            max_height = 510

            scale = min(
                max_width / image.get_width(),
                max_height / image.get_height()
            )

            new_size = (
                int(image.get_width() * scale),
                int(image.get_height() * scale)
            )

            self.character = pygame.transform.smoothscale(
                image,
                new_size
            )

        except (pygame.error, FileNotFoundError) as error:

            print(f"Could not load results image: {error}")

        # --------------------------------------------------
        # BUTTONS
        # --------------------------------------------------

        self.replay_button = pygame.Rect(
            420, 505, 155, 45
        )

        self.menu_button = pygame.Rect(
            590, 505, 155, 45
        )

        # --------------------------------------------------
        # RESULTS AND ANIMATION
        # --------------------------------------------------

        self.results = None

        self.rank = "D"
        self.rank_color = self.red

        self.animation_start = 0

    # --------------------------------------------------
    # ANIMATION HELPERS
    # --------------------------------------------------

    def get_elapsed(self):

        if self.animation_start == 0:
            return 0

        return (
            pygame.time.get_ticks()
            - self.animation_start
        ) / 1000.0

    def ease_out(self, value):

        value = max(0.0, min(1.0, value))

        return 1 - (1 - value) ** 3

    def get_progress(self, elapsed, start, duration=0.45):

        return self.ease_out(
            (elapsed - start) / duration
        )

    def draw_faded(self, screen, surface, position, alpha):

        if alpha <= 0:
            return

        image = surface.copy()

        image.set_alpha(
            int(255 * min(1.0, alpha))
        )

        screen.blit(image, position)

    # --------------------------------------------------
    # SET RESULTS
    # --------------------------------------------------

    def set_results(self, results):

        self.results = results

        accuracy = results["accuracy"]

        if accuracy >= 95:
            self.rank = "S"
            self.rank_color = self.gold

        elif accuracy >= 85:
            self.rank = "A"
            self.rank_color = self.green

        elif accuracy >= 75:
            self.rank = "B"
            self.rank_color = self.cyan

        elif accuracy >= 60:
            self.rank = "C"
            self.rank_color = self.pink

        else:
            self.rank = "D"
            self.rank_color = self.red

        # Restart animation every time results are shown

        self.animation_start = pygame.time.get_ticks()

    # --------------------------------------------------
    # BACKGROUND
    # --------------------------------------------------

    def draw_background(self, screen):

        screen.fill(self.background)

        panel_rect = pygame.Rect(
            25, 25,
            SCREEN_WIDTH - 50,
            SCREEN_HEIGHT - 50
        )

        pygame.draw.rect(
            screen,
            self.panel,
            panel_rect,
            border_radius=20
        )

        pygame.draw.rect(
            screen,
            self.red,
            panel_rect,
            width=2,
            border_radius=20
        )

        # Vertical separator

        pygame.draw.line(
            screen,
            self.gold,
            (380, 65),
            (380, 535),
            2
        )

        pygame.draw.line(
            screen,
            self.red,
            (386, 65),
            (386, 535),
            1
        )

        # Decorative particles

        decorations = [
            (55, 65, 3),
            (350, 90, 2),
            (745, 65, 3),
            (55, 530, 2),
            (745, 530, 2),
            (400, 45, 2)
        ]

        for x, y, radius in decorations:

            pygame.draw.circle(
                screen,
                self.gold,
                (x, y),
                radius
            )

    # --------------------------------------------------
    # CHARACTER
    # --------------------------------------------------

    def draw_character(self, screen, elapsed):

        progress = self.get_progress(
            elapsed,
            0.0,
            0.75
        )

        if progress <= 0:
            return

        if self.character:

            rect = self.character.get_rect(
                center=(200, 295)
            )

            # Slide in from the left

            rect.x -= int(
                65 * (1 - progress)
            )

            self.draw_faded(
                screen,
                self.character,
                rect.topleft,
                progress
            )

        else:

            placeholder = self.small_font.render(
                "TOUHOU",
                True,
                self.gold
            )

            rect = placeholder.get_rect(
                center=(200, 295)
            )

            self.draw_faded(
                screen,
                placeholder,
                rect.topleft,
                progress
            )

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def draw_header(self, screen, elapsed):

        progress = self.get_progress(
            elapsed,
            0.45,
            0.45
        )

        if progress <= 0:
            return

        title = self.title_font.render(
            "GAME COMPLETE!",
            True,
            self.gold
        )

        subtitle = self.small_font.render(
            "幻想郷  •  GENSOKYO",
            True,
            self.gray
        )

        self.draw_faded(
            screen,
            title,
            title.get_rect(
                center=(570, 85)
            ).topleft,
            progress
        )

        self.draw_faded(
            screen,
            subtitle,
            subtitle.get_rect(
                center=(570, 120)
            ).topleft,
            progress
        )

        # Decorative line

        line_layer = pygame.Surface(
            (SCREEN_WIDTH, SCREEN_HEIGHT),
            pygame.SRCALPHA
        )

        pygame.draw.line(
            line_layer,
            (*self.gold, int(255 * progress)),
            (420, 145),
            (720, 145),
            2
        )

        pygame.draw.circle(
            line_layer,
            (*self.pink, int(255 * progress)),
            (570, 145),
            4
        )

        screen.blit(line_layer, (0, 0))

    # --------------------------------------------------
    # RANK
    # --------------------------------------------------

    def draw_rank(self, screen, elapsed):

        progress = self.get_progress(
            elapsed,
            0.85,
            0.55
        )

        if progress <= 0:
            return

        center = (570, 235)

        # Circle grows into position

        radius = max(
            1,
            int(72 * (0.65 + 0.35 * progress))
        )

        layer = pygame.Surface(
            (SCREEN_WIDTH, SCREEN_HEIGHT),
            pygame.SRCALPHA
        )

        alpha = int(255 * progress)

        pygame.draw.circle(
            layer,
            (75, 38, 65, alpha),
            center,
            radius
        )

        pygame.draw.circle(
            layer,
            (*self.red, alpha),
            center,
            radius,
            2
        )

        pygame.draw.circle(
            layer,
            (*self.gold, alpha),
            center,
            max(1, radius - 9),
            1
        )

        screen.blit(layer, (0, 0))

        # Rank letter scales up

        rank_text = self.rank_font.render(
            self.rank,
            True,
            self.rank_color
        )

        scale = 0.65 + 0.35 * progress

        scaled_rank = pygame.transform.smoothscale(
            rank_text,
            (
                max(1, int(rank_text.get_width() * scale)),
                max(1, int(rank_text.get_height() * scale))
            )
        )

        scaled_rank.set_alpha(alpha)

        screen.blit(
            scaled_rank,
            scaled_rank.get_rect(
                center=center
            )
        )

        label = self.small_font.render(
            "YOUR RANK",
            True,
            self.white
        )

        self.draw_faded(
            screen,
            label,
            label.get_rect(
                center=(570, 310)
            ).topleft,
            progress
        )

    # --------------------------------------------------
    # SCORE
    # --------------------------------------------------

    def draw_score(self, screen, elapsed):

        progress = self.get_progress(
            elapsed,
            1.35,
            0.45
        )

        if progress <= 0:
            return

        score_text = self.score_font.render(
            f"{self.results['score']} POINTS",
            True,
            self.gold
        )

        self.draw_faded(
            screen,
            score_text,
            score_text.get_rect(
                center=(570, 360)
            ).topleft,
            progress
        )

    # --------------------------------------------------
    # STATISTICS
    # --------------------------------------------------

    def draw_statistics(self, screen, elapsed):

        stats = [
            (
                "CORRECT",
                f"{self.results['correct']}/{self.results['total']}",
                self.green,
                (475, 415),
                1.65
            ),
            (
                "WRONG",
                str(self.results["wrong"]),
                self.red,
                (665, 415),
                1.80
            ),
            (
                "ACCURACY",
                f"{self.results['accuracy']:.1f}%",
                self.cyan,
                (475, 465),
                1.95
            ),
            (
                "BEST COMBO",
                str(self.results["best_streak"]),
                self.gold,
                (665, 465),
                2.10
            )
        ]

        for label, value, color, position, start in stats:

            progress = self.get_progress(
                elapsed,
                start,
                0.35
            )

            if progress <= 0:
                continue

            x, y = position

            label_surface = self.small_font.render(
                label,
                True,
                self.gray
            )

            value_surface = self.info_font.render(
                value,
                True,
                color
            )

            self.draw_faded(
                screen,
                label_surface,
                label_surface.get_rect(
                    center=(x, y)
                ).topleft,
                progress
            )

            self.draw_faded(
                screen,
                value_surface,
                value_surface.get_rect(
                    center=(x, y + 23)
                ).topleft,
                progress
            )

    # --------------------------------------------------
    # BUTTONS
    # --------------------------------------------------

    def draw_button(self, screen, rect, label, alpha):

        if alpha <= 0:
            return

        layer = pygame.Surface(
            (rect.width, rect.height),
            pygame.SRCALPHA
        )

        mouse_pos = pygame.mouse.get_pos()

        hovered = rect.collidepoint(mouse_pos)

        background = (
            (75, 48, 85)
            if hovered
            else self.panel_light
        )

        border = (
            self.gold
            if hovered
            else self.red
        )

        pygame.draw.rect(
            layer,
            (*background, int(255 * alpha)),
            layer.get_rect(),
            border_radius=9
        )

        pygame.draw.rect(
            layer,
            (*border, int(255 * alpha)),
            layer.get_rect(),
            width=2,
            border_radius=9
        )

        text = self.button_font.render(
            label,
            True,
            self.white
        )

        text.set_alpha(
            int(255 * alpha)
        )

        layer.blit(
            text,
            text.get_rect(
                center=layer.get_rect().center
            )
        )

        screen.blit(
            layer,
            rect.topleft
        )

    # --------------------------------------------------
    # DRAW
    # --------------------------------------------------

    def draw(self, screen):

        if self.results is None:
            return

        elapsed = self.get_elapsed()

        self.draw_background(screen)

        self.draw_character(
            screen,
            elapsed
        )

        self.draw_header(
            screen,
            elapsed
        )

        self.draw_rank(
            screen,
            elapsed
        )

        self.draw_score(
            screen,
            elapsed
        )

        self.draw_statistics(
            screen,
            elapsed
        )

        # Buttons appear last

        button_progress = self.get_progress(
            elapsed,
            2.25,
            0.35
        )

        self.draw_button(
            screen,
            self.replay_button,
            "PLAY AGAIN",
            button_progress
        )

        self.draw_button(
            screen,
            self.menu_button,
            "MAIN MENU",
            button_progress
        )

    # --------------------------------------------------
    # EVENTS
    # --------------------------------------------------

    def handle_event(self, event):

        # Prevent accidental clicks during the animation

        if self.get_elapsed() < self.ANIMATION_DURATION:
            return None

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:
                return "replay"

            if event.key == pygame.K_ESCAPE:
                return "menu"

        if event.type == pygame.FINGERDOWN:
            event_pos = (
                int(event.x * SCREEN_WIDTH),
                int(event.y * SCREEN_HEIGHT),
            )
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            event_pos = event.pos
        else:
            event_pos = None

        if event_pos is not None:

            if self.replay_button.collidepoint(event_pos):
                return "replay"

            if self.menu_button.collidepoint(event_pos):
                return "menu"

        return None


import pygame
from pathlib import Path

from settings import SCREEN_WIDTH, SCREEN_HEIGHT


class ResultsScreen:

    def __init__(self):

        # --------------------------------------------------
        # COLORS
        # --------------------------------------------------

        self.background = (20, 17, 35)
        self.background_light = (39, 29, 52)

        self.white = (250, 240, 225)
        self.cream = (235, 218, 190)

        self.red = (205, 55, 65)
        self.red_light = (245, 105, 110)
        self.red_dark = (115, 35, 48)

        self.gold = (220, 180, 105)
        self.gray = (170, 160, 170)

        self.green = (120, 210, 155)
        self.cyan = (120, 200, 220)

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

        try:

            self.title_font = pygame.font.Font(
                str(font_path), 34
            )

            self.rank_font = pygame.font.Font(
                str(font_path), 100
            )

            self.score_font = pygame.font.Font(
                str(font_path), 29
            )

            self.info_font = pygame.font.Font(
                str(font_path), 19
            )

            self.small_font = pygame.font.Font(
                str(font_path), 14
            )

            self.button_font = pygame.font.Font(
                str(font_path), 23
            )

        except (pygame.error, FileNotFoundError):

            self.title_font = pygame.font.SysFont(
                "arial", 34, bold=True
            )

            self.rank_font = pygame.font.SysFont(
                "arial", 100, bold=True
            )

            self.score_font = pygame.font.SysFont(
                "arial", 29, bold=True
            )

            self.info_font = pygame.font.SysFont(
                "arial", 19
            )

            self.small_font = pygame.font.SysFont(
                "arial", 14
            )

            self.button_font = pygame.font.SysFont(
                "arial", 23, bold=True
            )

        # --------------------------------------------------
        # MENU OPTIONS
        # --------------------------------------------------

        self.replay_button = pygame.Rect(
            250, 485, 300, 45
        )

        self.menu_button = pygame.Rect(
            250, 535, 300, 45
        )

        self.buttons = [
            {
                "rect": self.replay_button,
                "label": "PLAY AGAIN",
                "action": "replay"
            },
            {
                "rect": self.menu_button,
                "label": "MAIN MENU",
                "action": "menu"
            }
        ]

        # --------------------------------------------------
        # RESULTS DATA
        # --------------------------------------------------

        self.results = None
        self.rank = "D"
        self.rank_color = self.red_light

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
            self.rank_color = self.red_light

        else:

            self.rank = "D"
            self.rank_color = self.red_light

    # --------------------------------------------------
    # BACKGROUND
    # --------------------------------------------------

    def draw_background(self, screen):

        screen.fill(self.background)

        # Subtle right-side shading

        right_panel = pygame.Surface(
            (SCREEN_WIDTH // 2, SCREEN_HEIGHT),
            pygame.SRCALPHA
        )

        right_panel.fill((55, 32, 52, 65))

        screen.blit(
            right_panel,
            (SCREEN_WIDTH // 2, 0)
        )

        # Central ornamental circle

        center = (
            SCREEN_WIDTH // 2,
            205
        )

        pygame.draw.circle(
            screen,
            (75, 34, 48),
            center,
            105
        )

        pygame.draw.circle(
            screen,
            (105, 43, 53),
            center,
            92,
            2
        )

        pygame.draw.circle(
            screen,
            self.red_dark,
            center,
            112,
            1
        )

        # Decorative vertical lines

        pygame.draw.line(
            screen,
            self.red_dark,
            (55, 45),
            (55, SCREEN_HEIGHT - 45),
            2
        )

        pygame.draw.line(
            screen,
            self.gold,
            (61, 45),
            (61, SCREEN_HEIGHT - 45),
            1
        )

        pygame.draw.line(
            screen,
            self.red_dark,
            (SCREEN_WIDTH - 55, 45),
            (SCREEN_WIDTH - 55, SCREEN_HEIGHT - 45),
            2
        )

        # Decorative dots

        decorations = [
            (100, 85, 3),
            (700, 85, 3),
            (115, 440, 2),
            (685, 440, 2),
            (160, 555, 2),
            (640, 555, 2)
        ]

        for x, y, radius in decorations:

            pygame.draw.circle(
                screen,
                self.gold,
                (x, y),
                radius
            )

    # --------------------------------------------------
    # HEADER
    # --------------------------------------------------

    def draw_header(self, screen):

        heading = self.small_font.render(
            "幻想郷  •  GENSOKYO",
            True,
            self.gold
        )

        screen.blit(
            heading,
            heading.get_rect(
                center=(SCREEN_WIDTH // 2, 55)
            )
        )

        title = self.title_font.render(
            "GAME COMPLETE!",
            True,
            self.white
        )

        screen.blit(
            title,
            title.get_rect(
                center=(SCREEN_WIDTH // 2, 105)
            )
        )

        pygame.draw.line(
            screen,
            self.gold,
            (280, 135),
            (520, 135),
            2
        )

        pygame.draw.circle(
            screen,
            self.red_light,
            (SCREEN_WIDTH // 2, 135),
            4
        )

    # --------------------------------------------------
    # RANK
    # --------------------------------------------------

    def draw_rank(self, screen):

        rank_text = self.rank_font.render(
            self.rank,
            True,
            self.rank_color
        )

        screen.blit(
            rank_text,
            rank_text.get_rect(
                center=(SCREEN_WIDTH // 2, 205)
            )
        )

        rank_label = self.small_font.render(
            "YOUR RANK",
            True,
            self.cream
        )

        screen.blit(
            rank_label,
            rank_label.get_rect(
                center=(SCREEN_WIDTH // 2, 275)
            )
        )

    # --------------------------------------------------
    # SCORE
    # --------------------------------------------------

    def draw_score(self, screen):

        score_text = self.score_font.render(
            f"{self.results['score']} POINTS",
            True,
            self.gold
        )

        screen.blit(
            score_text,
            score_text.get_rect(
                center=(SCREEN_WIDTH // 2, 320)
            )
        )

    # --------------------------------------------------
    # STATISTICS
    # --------------------------------------------------

    def draw_statistics(self, screen):

        correct = self.results["correct"]
        total = self.results["total"]
        wrong = self.results["wrong"]
        accuracy = self.results["accuracy"]
        best_streak = self.results["best_streak"]

        statistics = [
            (
                f"CORRECT ANSWERS",
                f"{correct} / {total}",
                self.green
            ),
            (
                "WRONG ANSWERS",
                str(wrong),
                self.red_light
            ),
            (
                "ACCURACY",
                f"{accuracy:.1f}%",
                self.cyan
            ),
            (
                "BEST COMBO",
                str(best_streak),
                self.gold
            )
        ]

        positions = [
            (270, 390),
            (530, 390),
            (270, 435),
            (530, 435)
        ]

        for statistic, position in zip(
            statistics,
            positions
        ):

            label, value, color = statistic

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

            screen.blit(
                label_surface,
                label_surface.get_rect(
                    center=(x, y - 11)
                )
            )

            screen.blit(
                value_surface,
                value_surface.get_rect(
                    center=(x, y + 12)
                )
            )

    # --------------------------------------------------
    # MENU OPTIONS
    # --------------------------------------------------

    def draw_buttons(self, screen):

        mouse_pos = pygame.mouse.get_pos()

        for button in self.buttons:

            rect = button["rect"]
            label = button["label"]

            hovered = rect.collidepoint(
                mouse_pos
            )

            if hovered:

                color = self.red_light

                marker_x = rect.left + 65
                marker_y = rect.centery

                pygame.draw.polygon(
                    screen,
                    self.gold,
                    [
                        (marker_x, marker_y),
                        (marker_x - 9, marker_y - 7),
                        (marker_x - 9, marker_y + 7)
                    ]
                )

            else:

                color = self.cream

            text = self.button_font.render(
                label,
                True,
                color
            )

            screen.blit(
                text,
                text.get_rect(
                    center=rect.center
                )
            )

            if hovered:

                underline_width = min(
                    text.get_width(),
                    190
                )

                pygame.draw.line(
                    screen,
                    self.red_light,
                    (
                        rect.centerx - underline_width // 2,
                        rect.bottom - 3
                    ),
                    (
                        rect.centerx + underline_width // 2,
                        rect.bottom - 3
                    ),
                    2
                )

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    def draw_footer(self, screen):

        footer = self.small_font.render(
            "TOUHOU PROJECT  |  ENGLISH LEARNING",
            True,
            self.gray
        )

        screen.blit(
            footer,
            footer.get_rect(
                center=(SCREEN_WIDTH // 2, 585)
            )
        )

    # --------------------------------------------------
    # MAIN DRAW
    # --------------------------------------------------

    def draw(self, screen):

        if self.results is None:
            return

        self.draw_background(screen)
        self.draw_header(screen)
        self.draw_rank(screen)
        self.draw_score(screen)
        self.draw_statistics(screen)
        self.draw_buttons(screen)
        self.draw_footer(screen)

    # --------------------------------------------------
    # EVENTS
    # --------------------------------------------------

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r:
                return "replay"

            if event.key == pygame.K_ESCAPE:
                return "menu"

        if (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
        ):

            for button in self.buttons:

                if button["rect"].collidepoint(
                    event.pos
                ):

                    return button["action"]

        return None

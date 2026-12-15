
import pygame

from settings import SCREEN_WIDTH, SCREEN_HEIGHT


class ResultsScreen:

    def __init__(self):

        self.background = (18, 13, 35)
        self.panel = (35, 23, 61)

        self.pink = (255, 125, 190)
        self.cyan = (120, 220, 255)
        self.white = (245, 240, 255)
        self.gray = (180, 170, 195)
        self.yellow = (255, 220, 80)

        self.green = (120, 230, 160)

        self.title_font = pygame.font.SysFont(
            "arial", 38, bold=True
        )

        self.rank_font = pygame.font.SysFont(
            "arial", 76, bold=True
        )

        self.info_font = pygame.font.SysFont(
            "arial", 22
        )

        self.small_font = pygame.font.SysFont(
            "arial", 17
        )

        self.button_font = pygame.font.SysFont(
            "arial", 20, bold=True
        )

        self.replay_button = pygame.Rect(
            SCREEN_WIDTH // 2 - 145,
            475,
            135,
            48
        )

        self.menu_button = pygame.Rect(
            SCREEN_WIDTH // 2 + 10,
            475,
            135,
            48
        )

        self.results = None
        self.rank = "D"
        self.rank_color = self.pink

    # --------------------------------------------------
    # SET RESULTS
    # --------------------------------------------------

    def set_results(self, results):

        self.results = results

        accuracy = results["accuracy"]

        if accuracy >= 95:
            self.rank = "S"
            self.rank_color = self.yellow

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
            self.rank_color = self.pink

    # --------------------------------------------------
    # DRAW PANEL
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

    # --------------------------------------------------
    # DRAW BUTTON
    # --------------------------------------------------

    def draw_button(self, screen, rect, label):

        mouse_pos = pygame.mouse.get_pos()

        hovered = rect.collidepoint(mouse_pos)

        color = (
            (85, 58, 115)
            if hovered
            else (55, 39, 82)
        )

        border = self.cyan if hovered else self.pink

        pygame.draw.rect(
            screen,
            color,
            rect,
            border_radius=10
        )

        pygame.draw.rect(
            screen,
            border,
            rect,
            width=2,
            border_radius=10
        )

        text = self.button_font.render(
            label,
            True,
            self.white
        )

        screen.blit(
            text,
            text.get_rect(center=rect.center)
        )

    # --------------------------------------------------
    # DRAW
    # --------------------------------------------------

    def draw(self, screen):

        if self.results is None:
            return

        self.draw_panel(screen)

        title = self.title_font.render(
            "GAME COMPLETE!",
            True,
            self.pink
        )

        screen.blit(
            title,
            title.get_rect(
                center=(SCREEN_WIDTH // 2, 75)
            )
        )

        # Rank

        rank_text = self.rank_font.render(
            self.rank,
            True,
            self.rank_color
        )

        screen.blit(
            rank_text,
            rank_text.get_rect(
                center=(SCREEN_WIDTH // 2, 165)
            )
        )

        rank_label = self.small_font.render(
            "YOUR RANK",
            True,
            self.gray
        )

        screen.blit(
            rank_label,
            rank_label.get_rect(
                center=(SCREEN_WIDTH // 2, 220)
            )
        )

        # Score

        score_text = self.title_font.render(
            f"{self.results['score']} POINTS",
            True,
            self.yellow
        )

        screen.blit(
            score_text,
            score_text.get_rect(
                center=(SCREEN_WIDTH // 2, 275)
            )
        )

        # Statistics

        statistics = [
            (
                f"CORRECT ANSWERS: "
                f"{self.results['correct']} / "
                f"{self.results['total']}"
            ),
            (
                f"WRONG ANSWERS: "
                f"{self.results['wrong']}"
            ),
            (
                f"ACCURACY: "
                f"{self.results['accuracy']:.1f}%"
            ),
            (
                f"BEST COMBO: "
                f"{self.results['best_streak']}"
            )
        ]

        y = 335

        for line in statistics:

            text = self.info_font.render(
                line,
                True,
                self.white
            )

            screen.blit(
                text,
                text.get_rect(
                    center=(SCREEN_WIDTH // 2, y)
                )
            )

            y += 30

        # Buttons

        self.draw_button(
            screen,
            self.replay_button,
            "PLAY AGAIN"
        )

        self.draw_button(
            screen,
            self.menu_button,
            "MAIN MENU"
        )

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

            if self.replay_button.collidepoint(event.pos):
                return "replay"

            if self.menu_button.collidepoint(event.pos):
                return "menu"

        return None

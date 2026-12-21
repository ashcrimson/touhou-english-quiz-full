
import pygame
import math
from pathlib import Path
from settings import SCREEN_WIDTH, SCREEN_HEIGHT


class Menu:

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
                str(font_path), 39
            )

            self.subtitle_font = pygame.font.Font(
                str(font_path), 17
            )

            self.menu_font = pygame.font.Font(
                str(font_path), 27
            )

            self.small_font = pygame.font.Font(
                str(font_path), 13
            )

        except (pygame.error, FileNotFoundError):

            self.title_font = pygame.font.SysFont(
                "arial", 39, bold=True
            )

            self.subtitle_font = pygame.font.SysFont(
                "arial", 17
            )

            self.menu_font = pygame.font.SysFont(
                "arial", 27, bold=True
            )

            self.small_font = pygame.font.SysFont(
                "arial", 13
            )

        # --------------------------------------------------
        # REIMU
        # --------------------------------------------------

        image_path = (
            base_dir
            / "assets"
            / "images"
            / "characters"
            / "Reimu Hakurei bajo los cerezos.png"
        )

        try:

            image = pygame.image.load(
                str(image_path)
            ).convert_alpha()

            max_width = 390
            max_height = 550

            scale = min(
                max_width / image.get_width(),
                max_height / image.get_height()
            )

            new_size = (
                int(image.get_width() * scale),
                int(image.get_height() * scale)
            )

            self.reimu = pygame.transform.smoothscale(
                image,
                new_size
            )

        except (pygame.error, FileNotFoundError) as error:

            print(
                f"Could not load Reimu image: {error}"
            )

            self.reimu = None

        # --------------------------------------------------
        # MENU OPTIONS
        # --------------------------------------------------

        self.buttons = []

        button_labels = [
            "START",
            "HOW TO PLAY",
            "QUIT"
        ]

        button_x = 430
        button_width = 340
        button_height = 55

        start_y = 335
        spacing = 64

        for i, label in enumerate(button_labels):

            rect = pygame.Rect(
                button_x,
                start_y + i * spacing,
                button_width,
                button_height
            )

            self.buttons.append({
                "rect": rect,
                "label": label
            })

        self.screen = None
        self.width = 800
        self.height = 600

    # --------------------------------------------------
    # BACKGROUND
    # --------------------------------------------------

    def draw_background(self):

        self.screen.fill(self.background)

        # Subtle right-side background

        right_panel = pygame.Surface(
            (self.width // 2, self.height),
            pygame.SRCALPHA
        )

        right_panel.fill((55, 32, 52, 65))

        self.screen.blit(
            right_panel,
            (self.width // 2, 0)
        )

        # Decorative vertical divider

        pygame.draw.line(
            self.screen,
            self.red_dark,
            (410, 45),
            (410, self.height - 45),
            2
        )

        pygame.draw.line(
            self.screen,
            self.gold,
            (416, 45),
            (416, self.height - 45),
            1
        )

        # Sun decoration

        pygame.draw.circle(
            self.screen,
            (75, 34, 48),
            (635, 170),
            112
        )

        pygame.draw.circle(
            self.screen,
            (105, 43, 53),
            (635, 170),
            96,
            2
        )

        # Small decorative dots

        decorations = [
            (445, 75, 3),
            (760, 85, 2),
            (745, 275, 3),
            (455, 535, 2),
            (755, 530, 3),
            (650, 570, 2)
        ]

        for x, y, radius in decorations:

            pygame.draw.circle(
                self.screen,
                self.gold,
                (x, y),
                radius
            )

        # Bottom decorative line

        pygame.draw.line(
            self.screen,
            self.red_dark,
            (455, 565),
            (760, 565),
            1
        )

    # --------------------------------------------------
    # CHARACTER
    # --------------------------------------------------

    def draw_character(self):

        if self.reimu:

            x = 15

            y = (
                self.height
                - self.reimu.get_height()
            ) // 2

            self.screen.blit(
                self.reimu,
                (x, y)
            )

    # --------------------------------------------------
    # TITLE
    # --------------------------------------------------

    def draw_title(self):

        center_x = 610

        # Japanese-style small heading

        heading = self.small_font.render(
            "幻想郷  •  GENSOKYO",
            True,
            self.gold
        )

        self.screen.blit(
            heading,
            heading.get_rect(
                center=(center_x, 65)
            )
        )

        # Main title

        title_1 = self.title_font.render(
            "TOUHOU",
            True,
            self.white
        )

        title_2 = self.title_font.render(
            "ENGLISH QUIZ",
            True,
            self.red_light
        )

        self.screen.blit(
            title_1,
            title_1.get_rect(
                center=(center_x, 125)
            )
        )

        self.screen.blit(
            title_2,
            title_2.get_rect(
                center=(center_x, 175)
            )
        )

        # Decorative underline

        pygame.draw.line(
            self.screen,
            self.gold,
            (485, 220),
            (735, 220),
            2
        )

        pygame.draw.circle(
            self.screen,
            self.red_light,
            (610, 220),
            4
        )

        # Description

        description = self.subtitle_font.render(
            "Test your English skills!",
            True,
            self.cream
        )

        self.screen.blit(
            description,
            description.get_rect(
                center=(center_x, 255)
            )
        )

    # --------------------------------------------------
    # MENU OPTIONS
    # --------------------------------------------------

    def draw_buttons(self):

        mouse_pos = pygame.mouse.get_pos()

        for button in self.buttons:

            rect = button["rect"]
            label = button["label"]

            hovered = rect.collidepoint(
                mouse_pos
            )

            if hovered:

                color = self.red_light
                marker_x = rect.left + 25

                # Selection marker

                pygame.draw.polygon(
                    self.screen,
                    self.gold,
                    [
                        (marker_x, rect.centery),
                        (marker_x - 9, rect.centery - 7),
                        (marker_x - 9, rect.centery + 7)
                    ]
                )

            else:

                color = self.cream

            text = self.menu_font.render(
                label,
                True,
                color
            )

            text_rect = text.get_rect(
                center=rect.center
            )

            self.screen.blit(
                text,
                text_rect
            )

            # Small underline on hover

            if hovered:

                underline_width = min(
                    text.get_width(),
                    190
                )

                pygame.draw.line(
                    self.screen,
                    self.red_light,
                    (
                        rect.centerx - underline_width // 2,
                        rect.bottom - 5
                    ),
                    (
                        rect.centerx + underline_width // 2,
                        rect.bottom - 5
                    ),
                    2
                )

    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    def draw_footer(self):

        footer = self.small_font.render(
            "TOUHOU PROJECT  |  ENGLISH LEARNING",
            True,
            self.gray
        )

        self.screen.blit(
            footer,
            footer.get_rect(
                center=(610, 550)
            )
        )

    # --------------------------------------------------
    # MAIN DRAW
    # --------------------------------------------------

    def draw(self, screen):

        self.screen = screen

        self.width = screen.get_width()
        self.height = screen.get_height()

        self.draw_background()
        self.draw_character()
        self.draw_title()
        self.draw_buttons()
        self.draw_footer()

    # --------------------------------------------------
    # INPUT
    # --------------------------------------------------

    def handle_event(self, event):

        # Safari/iOS can deliver a real finger event instead of the
        # mouse event that Pygbag commonly emulates on Android.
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

            for button in self.buttons:

                if button["rect"].collidepoint(event_pos):

                    label = button["label"]

                    if label == "START":
                        return "play"

                    elif label == "HOW TO PLAY":
                        return "help"

                    elif label == "QUIT":
                        return "quit"

        return None

    # --------------------------------------------------
    # UPDATE
    # --------------------------------------------------

    def update(self):
        pass

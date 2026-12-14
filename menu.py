
import pygame
from pathlib import Path


class Menu:
    def __init__(self):

        # Colores
        self.background = (18, 13, 35)
        self.panel_color = (35, 23, 61)
        self.pink = (255, 125, 190)
        self.cyan = (120, 220, 255)
        self.white = (245, 240, 255)
        self.gray = (170, 160, 190)

        # Fuentes
        self.title_font = pygame.font.SysFont("arial", 42, bold=True)
        self.subtitle_font = pygame.font.SysFont("arial", 19)
        self.button_font = pygame.font.SysFont("arial", 23, bold=True)

        # Cargar a Reimu
        image_path = (
            Path(__file__).parent
            / "assets"
            / "images"
            / "characters"
            / "Reimu Hakurei bajo los cerezos.png"
        )

        try:
            image = pygame.image.load(str(image_path)).convert_alpha()

            # Ajustar imagen sin deformarla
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

            self.reimu = pygame.transform.smoothscale(image, new_size)

        except (pygame.error, FileNotFoundError) as error:
            print(f"No se pudo cargar la imagen de Reimu: {error}")
            self.reimu = None

        # Botones
        self.buttons = []
        button_labels = ["START", "HOW TO PLAY", "QUIT"]

        button_x = 475
        button_y = 310
        button_width = 270
        button_height = 58
        spacing = 18

        for i, label in enumerate(button_labels):
            rect = pygame.Rect(
                button_x,
                button_y + i * (button_height + spacing),
                button_width,
                button_height
            )

            self.buttons.append({
                "rect": rect,
                "label": label
            })

    def draw_background(self):
        self.screen.fill(self.background)

        # Decoración del fondo
        for x, y, radius in [
            (70, 70, 3),
            (420, 80, 2),
            (750, 120, 3),
            (390, 520, 2),
            (740, 500, 4),
            (60, 480, 2)
        ]:
            pygame.draw.circle(
                self.screen, self.cyan, (x, y), radius
            )

        # Panel derecho
        panel = pygame.Rect(440, 35, 335, 530)

        pygame.draw.rect(
            self.screen,
            self.panel_color,
            panel,
            border_radius=22
        )

        pygame.draw.rect(
            self.screen,
            self.pink,
            panel,
            width=2,
            border_radius=22
        )

    def draw_character(self):
        if self.reimu:
            x = 25
            y = (self.height - self.reimu.get_height()) // 2

            self.screen.blit(self.reimu, (x, y))

    def draw_title(self):
        title = self.title_font.render(
            "TOUHOU", True, self.white
        )

        subtitle = self.title_font.render(
            "ENGLISH QUIZ", True, self.pink
        )

        self.screen.blit(title, (470, 95))
        self.screen.blit(subtitle, (470, 145))

        description = self.subtitle_font.render(
            "Test your English skills!", True, self.gray
        )

        self.screen.blit(description, (475, 215))

    def draw_buttons(self):
        mouse_pos = pygame.mouse.get_pos()

        for button in self.buttons:
            rect = button["rect"]
            hovered = rect.collidepoint(mouse_pos)

            color = (75, 48, 105) if hovered else (51, 36, 78)
            border_color = self.cyan if hovered else self.pink

            pygame.draw.rect(
                self.screen,
                color,
                rect,
                border_radius=12
            )

            pygame.draw.rect(
                self.screen,
                border_color,
                rect,
                width=2,
                border_radius=12
            )

            text = self.button_font.render(
                button["label"],
                True,
                self.white
            )

            text_rect = text.get_rect(center=rect.center)
            self.screen.blit(text, text_rect)

    def draw(self, screen):
        self.screen = screen
        self.height = screen.get_height()

        self.draw_background()
        self.draw_character()
        self.draw_title()
        self.draw_buttons()

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for button in self.buttons:
                if button["rect"].collidepoint(event.pos):
                    if button["label"] == "START":
                        return "play"
                    elif button["label"] == "HOW TO PLAY":
                        return "help"
                    elif button["label"] == "QUIT":
                        return "quit"

        return None

    def update(self):
        pass

        return None

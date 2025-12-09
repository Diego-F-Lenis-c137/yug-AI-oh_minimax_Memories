import pygame
import sys

# --- Window Configuration ---
WIDTH, HEIGHT = 1200, 800
screen = None

# --- Colors ---
BG_COLOR = (20, 100, 50)
DECK_COLOR = (100, 50, 150)
HAND_COLOR = (200, 150, 50)
GRAVEYARD_COLOR = (80, 80, 80)
MONSTER_ZONE_COLOR = (50, 150, 200)
CARD_FACE_COLOR = (240, 220, 180)
CARD_BACK_COLOR = (40, 40, 60)
TEXT_COLOR = (255, 255, 255)
BORDER_COLOR = (255, 255, 255)

# Font placeholders (real init happens later)
font = None
small_font = None


def init_graphics():
    """Initialize pygame and screen properly when UI is launched."""
    global screen, font, small_font

    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Yu-Gi-Oh Game")

    font = pygame.font.Font(None, 24)
    small_font = pygame.font.Font(None, 18)


class Card:
    def __init__(self, x, y, width, height, face_up=False):
        self.rect = pygame.Rect(x, y, width, height)
        self.face_up = face_up

    def draw(self, surface):
        color = CARD_FACE_COLOR if self.face_up else CARD_BACK_COLOR
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, BORDER_COLOR, self.rect, 2)


class GameInterface:
    def __init__(self, game):
        print("Inicializando interfaz...")
        self.game = game

        self.deck1 = game.deck1
        self.deck2 = game.deck2

        # Load images safely
        for i in range(len(self.deck1)):
            try:
                img = pygame.image.load(self.deck1[i].image).convert_alpha()
                img = pygame.transform.scale(img, (img.get_width() // 10, img.get_height() // 10))
                self.deck1[i].image = img
            except:
                self.deck1[i].image = None

        for i in range(len(self.deck2)):
            try:
                img = pygame.image.load(self.deck2[i].image).convert_alpha()
                img = pygame.transform.scale(img, (img.get_width() // 10, img.get_height() // 10))
                self.deck2[i].image = img
            except:
                self.deck2[i].image = None

        self.hand1 = game.hand1
        self.hand2 = game.hand2
        self.summoned1 = game.summoned1
        self.summoned2 = game.summoned2
        self.cem1 = game.cem1
        self.cem2 = game.cem2

        self.card_width = 62
        self.card_height = 90
        self.card_spacing = 10

        # Mock visual state (not logic state)
        self.player1_hand = [Card(0, 0, self.card_width, self.card_height, True) for _ in range(5)]
        self.player1_monsters = [None] * 5
        self.player1_deck = [Card(0, 0, self.card_width, self.card_height, False) for _ in range(30)]
        self.player1_graveyard = []

        self.player2_hand = [Card(0, 0, self.card_width, self.card_height, False) for _ in range(5)]
        self.player2_monsters = [None] * 5
        self.player2_deck = [Card(0, 0, self.card_width, self.card_height, False) for _ in range(30)]
        self.player2_graveyard = []

    def draw_zone_background(self, surface, rect, color, label):
        pygame.draw.rect(surface, color, rect)
        pygame.draw.rect(surface, BORDER_COLOR, rect, 3)

        text = small_font.render(label, True, TEXT_COLOR)
        text_rect = text.get_rect(center=(rect.centerx, rect.top - 15))
        surface.blit(text, text_rect)

    def draw_player_field(self, surface, y_base, hand, monsters, deck, graveyard, player_name, flip_layout=False):
        margin = 50
        zone_height = 120

        if flip_layout:
            graveyard_y = y_base
            deck_y = y_base
            hand_y = y_base + zone_height - 40
            monsters_y = y_base + 2 * zone_height - 20
        else:
            deck_y = (y_base + 2 * zone_height) - 20
            monsters_y = y_base
            graveyard_y = deck_y
            hand_y = monsters_y + zone_height + 20

        # Hand area
        hand_width = len(hand) * (self.card_width + self.card_spacing) + 20
        hand_rect = pygame.Rect(WIDTH // 2 - hand_width // 2, hand_y, hand_width, zone_height)
        self.draw_zone_background(surface, hand_rect, HAND_COLOR, f"{player_name} - MANO ({len(hand)})")

        for i, card in enumerate(hand):
            card.rect.x = hand_rect.x + 10 + i * (self.card_width + self.card_spacing)
            card.rect.y = hand_y + 15
            card.draw(surface)

        # Monster area
        monsters_width = 5 * (self.card_width + self.card_spacing) + 20
        monsters_rect = pygame.Rect(WIDTH // 2 - monsters_width // 2, monsters_y, monsters_width, zone_height)
        self.draw_zone_background(surface, monsters_rect, MONSTER_ZONE_COLOR, f"{player_name} - ZONA DE MONSTRUOS")

        for i in range(5):
            x = monsters_rect.x + 10 + i * (self.card_width + self.card_spacing)
            y = monsters_y + 15

            if monsters[i] is None:
                empty_rect = pygame.Rect(x, y, self.card_width, self.card_height)
                pygame.draw.rect(surface, (100, 100, 100), empty_rect, 2)
            else:
                monsters[i].rect.x = x
                monsters[i].rect.y = y
                monsters[i].draw(surface)

        # Deck and Graveyard
        deck_rect = pygame.Rect(margin, deck_y, 80, zone_height)
        self.draw_zone_background(surface, deck_rect, DECK_COLOR, f"BARAJA ({len(deck)})")

        grave_rect = pygame.Rect(WIDTH - margin - 80, graveyard_y, 80, zone_height)
        self.draw_zone_background(surface, grave_rect, GRAVEYARD_COLOR, f"CEMENTERIO ({len(graveyard)})")

    def draw(self):
        screen.fill(BG_COLOR)

        title = font.render("YU-GI-OH GAME", True, TEXT_COLOR)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, 20)))

        self.draw_player_field(screen, 50,
                               self.player2_hand,
                               self.player2_monsters,
                               self.player2_deck,
                               self.player2_graveyard,
                               "JUGADOR 2",
                               flip_layout=True)

        pygame.draw.line(screen, BORDER_COLOR, (0, HEIGHT // 2), (WIDTH, HEIGHT // 2), 3)

        self.draw_player_field(screen, HEIGHT // 2 + 50,
                               self.player1_hand,
                               self.player1_monsters,
                               self.player1_deck,
                               self.player1_graveyard,
                               "JUGADOR 1")

    def main(self):
        init_graphics()  # ensures this runs only when called

        clock = pygame.time.Clock()
        running = True

        print("Interfaz iniciada")

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

            self.draw()
            pygame.display.flip()
            clock.tick(60)

        pygame.quit()
        sys.exit()

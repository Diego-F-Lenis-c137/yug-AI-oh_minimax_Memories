import pygame
import sys
   

# Inicializar Pygame
pygame.init()

# Configuración de la ventana
WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Yu-Gi-Oh Game")

# Colores
BG_COLOR = (20, 100, 50)  # Verde oscuro para el tablero
DECK_COLOR = (100, 50, 150)  # Morado para baraja
HAND_COLOR = (200, 150, 50)  # Dorado para mano
GRAVEYARD_COLOR = (80, 80, 80)  # Gris para cementerio
MONSTER_ZONE_COLOR = (50, 150, 200)  # Azul para zona de monstruos
CARD_FACE_COLOR = (240, 220, 180)  # Beige claro para cara de carta
CARD_BACK_COLOR = (40, 40, 60)  # Azul oscuro para reverso
TEXT_COLOR = (255, 255, 255)
BORDER_COLOR = (255, 255, 255)

# Fuente
font = pygame.font.Font(None, 24)
small_font = pygame.font.Font(None, 18)

class Card:
    def __init__(self, x, y, width, height, face_up=False):
        self.rect = pygame.Rect(x, y, width, height)
        self.face_up = face_up

    
    def draw(self, surface):
        # Color según si está boca arriba o abajo
        color = CARD_FACE_COLOR if self.face_up else CARD_BACK_COLOR
        pygame.draw.rect(surface, color, self.rect)
        pygame.draw.rect(surface, BORDER_COLOR, self.rect, 2)

class GameInterface:
    def __init__(self,game):
        print(game)
        self.deck1 = game.deck1
        self.deck2 = game.deck2

        print("field y decks creados")
        for i in range(len(self.deck1)):
            self.deck1[i].image = pygame.image.load(self.deck1[i].image).convert_alpha()
            self.deck1[i].image = pygame.transform.scale(self.deck1[i].image, (self.deck1[i].image.get_width() // 10, self.deck1[i].image.get_height() // 10))
        for i in range(len(self.deck2)):
            self.deck2[i].image = pygame.image.load(self.deck2[i].image).convert_alpha()
            self.deck2[i].image = pygame.transform.scale(self.deck2[i].image, (self.deck2[i].image.get_width() // 10, self.deck2[i].image.get_height() // 10))
        print("imagenes escaladas")
        self.hand1 = game.hand1
        self.hand2 = game.hand2
        self.summoned1 = game.summoned1
        self.summoned2 = game.summoned2
        self.cem1 = game.cem1
        self.cem2 = game.cem2
        print("zonas creadas")
        # Dimensiones de cartas
        self.card_width = 62
        self.card_height = 90
        self.card_spacing = 10
        
        # Simulación de datos (listas)
        self.player1_hand = [Card(0, 0, self.card_width, self.card_height, True) for _ in range(5)]
        self.player1_monsters = [None] * 5
        self.player1_deck = [Card(0, 0, self.card_width, self.card_height, False) for _ in range(30)]
        self.player1_graveyard = []
        
        self.player2_hand = [Card(0, 0, self.card_width, self.card_height, False) for _ in range(5)]
        self.player2_monsters = [None] * 5
        self.player2_deck = [Card(0, 0, self.card_width, self.card_height, False) for _ in range(30)]
        self.player2_graveyard = []
        print("datos se simulan")
        # Añadir algunas cartas a las zonas de monstruos para visualización
        self.player1_monsters[1] = Card(0, 0, self.card_width, self.card_height, True)
        self.player1_monsters[3] = Card(0, 0, self.card_width, self.card_height, True)
        self.player2_monsters[0] = Card(0, 0, self.card_width, self.card_height, True)
        self.player2_monsters[4] = Card(0, 0, self.card_width, self.card_height, True)
        
        # Añadir algunas cartas al cementerio
        self.player1_graveyard = [Card(0, 0, self.card_width, self.card_height, True) for _ in range(3)]
        self.player2_graveyard = [Card(0, 0, self.card_width, self.card_height, True) for _ in range(2)]
        print("interfaz creada")
        
        main(game)

    def draw_zone_background(self, surface, rect, color, label):
        """Dibuja el fondo de una zona con su etiqueta"""
        pygame.draw.rect(surface, color, rect)
        pygame.draw.rect(surface, BORDER_COLOR, rect, 3)
        text = small_font.render(label, True, TEXT_COLOR)
        text_rect = text.get_rect(center=(rect.centerx, rect.top - 15))
        surface.blit(text, text_rect)
    
    def draw_player_field(self, surface, y_base, hand, monsters, deck, graveyard, player_name, flip_layout=False):
        """Dibuja el campo de un jugador"""
        # Espaciado y posiciones
        margin = 50
        zone_height = 120
        
        # Ajustar orientación según jugador
        if flip_layout:
            # Jugador 2 (arriba) - invertir orden
            graveyard_y = y_base
            deck_y = y_base
            hand_y = y_base + zone_height - 40
            monsters_y = y_base + 2 * zone_height - 20
        else:
            # Jugador 1 (abajo)
            deck_y = (y_base + 2 * zone_height) -20
            monsters_y = y_base 
            graveyard_y = deck_y 
            hand_y = monsters_y + zone_height + 20
        
        # Zona de mano
        hand_width = len(hand) * (self.card_width + self.card_spacing) + 20
        hand_rect = pygame.Rect(WIDTH // 2 - hand_width // 2, hand_y, hand_width, zone_height)
        self.draw_zone_background(surface, hand_rect, HAND_COLOR, f"{player_name} - MANO ({len(hand)})")
        
        for i, card in enumerate(hand):
            card.rect.x = hand_rect.x + 10 + i * (self.card_width + self.card_spacing)
            card.rect.y = hand_y + 15
            card.draw(surface)
        
        # Zona de monstruos (5 espacios)
        monsters_width = 5 * (self.card_width + self.card_spacing) + 20
        monsters_rect = pygame.Rect(WIDTH // 2 - monsters_width // 2, monsters_y, monsters_width, zone_height)
        self.draw_zone_background(surface, monsters_rect, MONSTER_ZONE_COLOR, f"{player_name} - ZONA DE MONSTRUOS")
        
        for i in range(5):
            x = monsters_rect.x + 10 + i * (self.card_width + self.card_spacing)
            y = monsters_y + 15
            # Dibujar espacio vacío o carta
            if monsters[i] is None:
                empty_rect = pygame.Rect(x, y, self.card_width, self.card_height)
                pygame.draw.rect(surface, (100, 100, 100), empty_rect, 2)
            else:
                monsters[i].rect.x = x
                monsters[i].rect.y = y
                monsters[i].draw(surface)
        
        # Baraja (lado izquierdo)
        deck_rect = pygame.Rect(margin, deck_y, 80, zone_height)
        self.draw_zone_background(surface, deck_rect, DECK_COLOR, f"BARAJA ({len(deck)})")
        
        if deck:
            deck_card = deck[0]
            deck_card.rect.x = deck_rect.centerx - self.card_width // 2
            deck_card.rect.y = deck_y + 15
            deck_card.draw(surface)
        
        # Cementerio (lado derecho)
        grave_rect = pygame.Rect(WIDTH - margin - 80, graveyard_y, 80, zone_height)
        self.draw_zone_background(surface, grave_rect, GRAVEYARD_COLOR, f"CEMENTERIO ({len(graveyard)})")
        
        if graveyard:
            grave_card = graveyard[-1]  # Mostrar última carta
            grave_card.rect.x = grave_rect.centerx - self.card_width // 2
            grave_card.rect.y = graveyard_y + 15
            grave_card.draw(surface)
    
    def draw(self, surface):
        """Dibuja toda la interfaz"""
        surface.fill(BG_COLOR)
        
        # Título
        title = font.render("YU-GI-OH GAME", True, TEXT_COLOR)
        title_rect = title.get_rect(center=(WIDTH // 2, 20))
        surface.blit(title, title_rect)
        
        # Dibujar campo del Jugador 2 (arriba)
        self.draw_player_field(
            surface, 50, 
            self.player2_hand, 
            self.player2_monsters, 
            self.player2_deck, 
            self.player2_graveyard, 
            "JUGADOR 2", 
            flip_layout=True
        )
        
        # Línea divisoria
        pygame.draw.line(surface, BORDER_COLOR, (0, HEIGHT // 2), (WIDTH, HEIGHT // 2), 3)
        
        # Dibujar campo del Jugador 1 (abajo)
        self.draw_player_field(
            surface, HEIGHT // 2 + 50, 
            self.player1_hand, 
            self.player1_monsters, 
            self.player1_deck, 
            self.player1_graveyard, 
            "JUGADOR 1", 
            flip_layout=False
        )

def main(gamelog):
    clock = pygame.time.Clock()
    game = gamelog
    print("ui started")
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                # Ejemplo: presionar SPACE para voltear una carta
                elif event.key == pygame.K_SPACE:
                    if game.player1_hand:
                        game.player1_hand[0].face_up = not game.player1_hand[0].face_up
        
        game.draw(screen)
        print("screen drawn")
        pygame.display.flip()
        clock.tick(60)
        print("tick") 
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":

    main(self.game)
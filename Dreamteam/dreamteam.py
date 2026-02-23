import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 900, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dream Team - Pelea")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)

GRAVITY = 0.8
GROUND = HEIGHT - 100


class Player:
    def __init__(self, x, image_path, controls):
        self.start_x = x
        self.width = 200
        self.height = 200

        self.image_original = pygame.image.load(image_path).convert_alpha()
        self.image_original = pygame.transform.scale(self.image_original, (self.width, self.height))

        self.punch_img = pygame.image.load("piña3.png").convert_alpha()
        self.punch_img = pygame.transform.scale(self.punch_img, (60, 60))
        self.controls = controls
        self.reset()

    def reset(self):
        self.rect = pygame.Rect(self.start_x, GROUND - self.height, self.width, self.height)
        self.vel_y = 0
        self.on_ground = True
        self.health = 100
        self.attacking = False
        self.attack_cooldown = 0
        self.facing_right = True

    def move(self, keys):
        if winner:  # 🚫 No se mueve si hay ganador
            return

        if keys[self.controls["left"]]:
            self.rect.x -= 5
            self.facing_right = False

        if keys[self.controls["right"]]:
            self.rect.x += 5
            self.facing_right = True

        if keys[self.controls["jump"]] and self.on_ground:
            self.vel_y = -15
            self.on_ground = False

        self.vel_y += GRAVITY
        self.rect.y += self.vel_y

        if self.rect.y >= GROUND - self.height:
            self.rect.y = GROUND - self.height
            self.vel_y = 0
            self.on_ground = True

        self.rect.x = max(0, min(WIDTH - self.width, self.rect.x))

        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        else:
            self.attacking = False

    def attack(self):
        if not winner and self.attack_cooldown == 0:
            self.attacking = True
            self.attack_cooldown = 25

    def get_attack_rect(self):
        if self.facing_right:
            return pygame.Rect(self.rect.right, self.rect.y + 40, 50, 100)
        else:
            return pygame.Rect(self.rect.left - 50, self.rect.y + 40, 50, 100)

    def draw(self, surface):
        image = self.image_original

        if not self.facing_right:
            image = pygame.transform.flip(self.image_original, True, False)

        surface.blit(image, self.rect)

        if self.attacking:
            attack_rect = self.get_attack_rect()
    
            punch_image = self.punch_img
            if not self.facing_right:
                punch_image = pygame.transform.flip(self.punch_img, True, False)

            surface.blit(punch_image, attack_rect)

p1_controls = {
    "left": pygame.K_a,
    "right": pygame.K_d,
    "jump": pygame.K_w,
    "attack": pygame.K_f
}

p2_controls = {
    "left": pygame.K_LEFT,
    "right": pygame.K_RIGHT,
    "jump": pygame.K_UP,
    "attack": pygame.K_RETURN
}

player1 = Player(200, "Paturco.png", p1_controls)
player2 = Player(600, "luckysin.png", p2_controls)

winner = None

running = True
while running:
    clock.tick(60)
    screen.fill((25, 25, 25))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # 🔁 Reiniciar con R
    if keys[pygame.K_r]:
        winner = None
        player1.reset()
        player2.reset()

    player1.move(keys)
    player2.move(keys)

    if keys[player1.controls["attack"]]:
        player1.attack()

    if keys[player2.controls["attack"]]:
        player2.attack()

    # Colisiones (solo si no hay ganador)
    if not winner:
        if player1.attacking and player1.get_attack_rect().colliderect(player2.rect):
            player2.health -= 2

        if player2.attacking and player2.get_attack_rect().colliderect(player1.rect):
            player1.health -= 2

    player1.draw(screen)
    player2.draw(screen)

    pygame.draw.rect(screen, (0, 255, 0), (50, 50, player1.health * 2, 20))
    pygame.draw.rect(screen, (0, 255, 0), (WIDTH - 250, 50, player2.health * 2, 20))

    if player1.health <= 0:
        winner = "LUCKYCHILL GANA"
    if player2.health <= 0:
        winner = "PATURCO GANA"

    if winner:
        text = font.render(winner, True, (255, 0, 255))
        screen.blit(text, (WIDTH // 2 - 120, HEIGHT // 2))

        restart_text = font.render("Presiona R para reiniciar", True, (200, 2, 200))
        screen.blit(restart_text, (WIDTH // 2 - 170, HEIGHT // 2 + 40))

    pygame.display.flip()

pygame.quit()
sys.exit()
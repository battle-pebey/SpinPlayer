"""Fullscreen spinning photo + looping music. Hold ESC for 3 seconds to quit."""
import os
import sys
import pygame


def resource(rel):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel)


def main():
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load(resource("assets/music.mp3"))
    pygame.mixer.music.play(-1)  # loop forever

    flags = pygame.FULLSCREEN | pygame.NOFRAME
    screen = pygame.display.set_mode((0, 0), flags)
    pygame.display.set_caption("Spin Player")
    pygame.mouse.set_visible(False)
    pygame.event.set_grab(True)
    w, h = screen.get_size()

    photo = pygame.image.load(resource("assets/photo.png")).convert()
    # Fit the photo so it never clips while rotating (diagonal fits in the screen height)
    side = min(w, h)
    scale = side / max(photo.get_size())
    photo = pygame.transform.smoothscale(
        photo, (int(photo.get_width() * scale), int(photo.get_height() * scale))
    )

    font = pygame.font.SysFont(None, 28)
    hint_text = font.render("Hold ESC to exit", True, (255, 255, 255))
    hint_bg = pygame.Surface(hint_text.get_size()).convert_alpha()
    hint_bg.fill((0, 0, 0, 0))

    clock = pygame.time.Clock()
    angle = 0.0
    esc_down_since = None
    running = True
    while running:
        dt = clock.tick(60) / 1000.0
        for e in pygame.event.get():
            if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                esc_down_since = pygame.time.get_ticks()
            elif e.type == pygame.KEYUP and e.key == pygame.K_ESCAPE:
                esc_down_since = None
            elif e.type == pygame.QUIT:
                pass  # ignore Alt+F4 / close; app stays fullscreen
            elif e.type in (pygame.WINDOWFOCUSGAINED, pygame.WINDOWRESTORED, pygame.WINDOWMINIMIZED, pygame.WINDOWFOCUSLOST):
                if not pygame.display.get_surface().get_flags() & pygame.FULLSCREEN:
                    screen = pygame.display.set_mode((0, 0), flags)

        if esc_down_since is not None and pygame.time.get_ticks() - esc_down_since >= 3000:
            running = False

        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.play(-1)

        angle = (angle + 120 * dt) % 360  # degrees per second
        rotated = pygame.transform.rotozoom(photo, angle, 1.0)
        screen.fill((0, 0, 0))
        screen.blit(rotated, rotated.get_rect(center=(w // 2, h // 2)))

        # On-screen reminder of how to exit, always visible
        margin = 16
        hint_rect = hint_text.get_rect(bottomright=(w - margin, h - margin))
        pad = 8
        box = pygame.Surface((hint_rect.width + pad * 2, hint_rect.height + pad * 2), pygame.SRCALPHA)
        box.fill((0, 0, 0, 140))
        screen.blit(box, (hint_rect.left - pad, hint_rect.top - pad))
        screen.blit(hint_text, hint_rect)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()

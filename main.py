from sdk.render.camera import gl_camera
from sdk.layout.screens import title_screen
from sdk.util import *
from sdk.render import renderer
from sdk.game.tile import random_tile
from sdk.layout import screen
import commons

commons.logger.clear()

window.init("tetris3d", v(commons.config.get("resolution")), commons.fov, "assets/logo.png")
commons.camera = gl_camera([7.5, 9, 7.5])
commons.textureManager = renderer.texture_manager()

tile1 = random_tile()

t = title_screen()
screen.current.screens = [t]
screen.current.active_screen = t
clock = pygame.time.Clock()
timestep = fixed_timestep(60)

while True:
    elapsed = clock.tick() / 1000.0

    for e in pygame.event.get():
        match e.type:
            case pygame.WINDOWRESIZED:
                glMatrixMode(GL_PROJECTION); glLoadIdentity()
                gluPerspective(commons.fov, v(pygame.display.get_window_size()).aspect(), 0.01, 500)
                glMatrixMode(GL_MODELVIEW)
            case pygame.KEYDOWN:
                if e.key == K_F11:
                    pygame.display.toggle_fullscreen()
            case pygame.QUIT:
                pygame.quit(); exit()

        screen.current.active_screen.handle_event(e)

    timestep.advance(
        elapsed,
        lambda delta_time: screen.current.active_screen.tick(delta_time)
    )

    for s in screen.current.screens:
        s.draw()

    renderer.next()

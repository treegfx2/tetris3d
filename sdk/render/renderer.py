from operator import contains

from sdk.util import *
import commons
import inspect
from pathlib import Path

tile_size = 1

class texture_manager:
    def __init__(self):
        self.ready = False
        self.loaded = {}
        logger.info(f"texture_manager: initializing")
        for f in Path("assets/textures").rglob("*"):
            if f.is_file() and contains([".png", ".jpg", ".jpeg"], f.suffix):
                self.load(f.relative_to(Path("assets/textures")).as_posix())

        logger.info(f"texture_manager: ready")
        self.ready = True


    def load(self, path : str, name:str = ""):
        try:
            surface = pygame.image.load("assets/textures/" + path)

            tex_id = glGenTextures(1)
            glBindTexture(GL_TEXTURE_2D, tex_id)

            image_data = pygame.image.tostring(surface, "RGBA")

            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR) # far away
            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST) # up close

            glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, surface.get_width(), surface.get_height(), 0, GL_RGBA, GL_UNSIGNED_BYTE, image_data)

            if len(name) > 0: self.loaded[name] = (tex_id, surface)
            else: self.loaded[path] = (tex_id, surface)

            logger.info(f"texture_manager: loaded texture {path} as {tex_id}")
            return True

        except Exception as e:
            logger.fatal(f"texture_manager: couldn't load texture {path}: "+ str(e))
            return False

    def get(self, key):
        if self.ready:
            if contains(self.loaded, key): return self.loaded[key]
            else: return self.loaded["missing.png"]
        return None


class impl:
    @staticmethod
    def texture3d(texture:str, face:aabb, repeat:int = 1, texture_id = None):
        tex = commons.textureManager.get(texture)

        if texture_id: tid = texture_id
        else: tid = tex[0]

        glBindTexture(GL_TEXTURE_2D, tid)
        glEnable(GL_TEXTURE_2D)

        glBegin(GL_QUADS)
        glTexCoord2f(repeat, repeat); glVertex3f(*face.bottomleft)
        glTexCoord2f(0, repeat); glVertex3f(*face.bottomright)
        glTexCoord2f(0, 0); glVertex3f(*face.topright)
        glTexCoord2f(repeat, 0); glVertex3f(*face.topleft)
        glEnd()

        glDisable(GL_TEXTURE_2D)

    @staticmethod
    def texture2d(texture_name: str = "", pos=(0, 0), scale=(64,64), repeat=1, texture_id = None):
        assert not (len(texture_name) == 0 and texture_id is None)

        # prefer texture_id if existent
        if texture_id: tid = texture_id
        else: tid = commons.textureManager.get(texture_name)[0]

        glEnable(GL_TEXTURE_2D)
        glBindTexture(GL_TEXTURE_2D, tid)

        glBegin(GL_QUADS)

        glTexCoord2f(0, 0); glVertex2f(*pos)
        glTexCoord2f(repeat, 0); glVertex2f(pos[0]+scale[0], pos[1])
        glTexCoord2f(repeat, repeat); glVertex2f(pos[0]+scale[0], pos[1]+scale[1])
        glTexCoord2f(0, repeat); glVertex2f(pos[0], pos[1]+scale[1])
        glEnd()

        glDisable(GL_TEXTURE_2D)

    @staticmethod
    def text2d(text, font_size = 30, pos=(0, 0), color=(255, 255, 255), bg_color=None):
        try:
            font = pygame.font.Font(None, font_size)
            surface = font.render(text, True, color)
            surface = surface.convert_alpha()

            image_data = pygame.image.tostring(surface, "RGBA")

            tex_id = glGenTextures(1)
            glBindTexture(GL_TEXTURE_2D, tex_id)
            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)
            glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)
            glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, surface.get_width(), surface.get_height(), 0, GL_RGBA,
                         GL_UNSIGNED_BYTE, image_data)

            pos = (pos[0], pos[1] - surface.get_height())
            if bg_color:
                impl.quad2d(pos, surface.get_size(), bg_color)
            impl.texture2d("", pos, surface.get_size(), texture_id=tex_id)

            glDeleteTextures(1, [tex_id])
        except Exception as e:
            logger.error(f"impl.text2d: {e}")


    @staticmethod
    def quad2d(pos=(0, 0), scale=(64, 64), color=(255, 255, 255)):
        glColor3f(color[0] / 255.0, color[1] / 255.0, color[2] / 255.0) # normalize

        glBegin(GL_QUADS)

        glTexCoord2f(0, 0); glVertex2f(*pos)
        glTexCoord2f(1, 0); glVertex2f(pos[0] + scale[0], pos[1])
        glTexCoord2f(1, 1); glVertex2f(pos[0] + scale[0], pos[1] + scale[1])
        glTexCoord2f(0, 1); glVertex2f(pos[0], pos[1] + scale[1])

        glEnd(); glColor3f(1.0, 1.0, 1.0) # reset color

    @staticmethod
    def line2d(p1, p2, color=(255, 255, 255), thickness = 5):
        glColor3f(color[0] / 255.0, color[1] / 255.0, color[2] / 255.0)
        glLineWidth(thickness); glDisable(GL_LINE_SMOOTH)

        glBegin(GL_LINES)
        glVertex2f(*p1); glVertex2f(*p2)
        glEnd()

        glColor3f(1.0, 1.0, 1.0)


draw_list_3d = []
draw_list_2d = []

font_cache = {} # super necessary

class o2d:
    @staticmethod
    def texture(texture_name: str, pos=(0, 0), scale=(64, 64), repeat=1):
        global draw_list_2d
        draw_list_2d.append((impl.texture2d, locals()))

    @staticmethod
    def text(text, pos = (0,0), color = (255,255,255), bg_color = None, font_size = 32):
        global draw_list_2d
        draw_list_2d.append((impl.text2d, locals()))

    @staticmethod
    def line(p1, p2, color=(255, 255, 255), thickness = 5):
        global draw_list_2d
        draw_list_2d.append((impl.line2d, locals()))


class o3d:
    @staticmethod
    def texture(texture:str, face:aabb, repeat:int = 1):
        global draw_list_3d
        draw_list_3d.append((impl.texture3d, locals()))

    @staticmethod
    def box(texture: str, pos, scale, repeat: int = 1):
        global draw_list_3d

        s = scale/2

        # this is not ai i actually wrote this please believe me

        a = (pos[0] + s, pos[1] + s, pos[2] + s)    #          d
        b = (pos[0] - s, pos[1] + s, pos[2] + s)    #    a          c
        c = (pos[0] - s, pos[1] + s, pos[2] - s)    #          b             \x  |y  /z
        d = (pos[0] + s, pos[1] + s, pos[2] - s)    #    e          g
                                                    #          f
        e = (pos[0] + s, pos[1] - s, pos[2] + s)
        f = (pos[0] - s, pos[1] - s, pos[2] + s)
        g = (pos[0] - s, pos[1] - s, pos[2] - s)
        h = (pos[0] + s, pos[1] - s, pos[2] - s)

        faces = [aabb(a,d,e,h), aabb(d,c,h,g), aabb(c,b,g,f), aabb(b,a,f,e), aabb(a,b,d,c), aabb(e,f,h,g)]

        for face in faces:
            draw_list_3d.append((impl.texture3d, {"texture": texture, "face": face, "repeat": repeat}))


def draw_field(_field):
    # draw box for every filled space in the field per layer
    for height in range(len(_field.array)):
        for i in range(len(_field.array[height])):
            for j in range(len(_field.array[height][i])):
                if _field.array[height][i][j] == 1:
                    pos = (j * tile_size, height + tile_size / 2, i * tile_size)
                    texture = f"tile/{_field.colors[height][i][j]}.png"
                    o3d.box(texture, pos, tile_size)

def draw_tile(_tile):
    # draw box for every filled space in the tile
    texture = f"tile/{_tile.color}.png"
    for i in range(len(_tile.array)):
        for j in range(len(_tile.array[i])):
            if _tile.array[i][j]:
                x = (_tile.pos[1] + j) * tile_size
                y = _tile.height + tile_size / 2
                z = (_tile.pos[0] + i) * tile_size
                pos = (x, y, z)
                o3d.box(texture, pos, tile_size)

def draw_transparent_tile(_tile):
    # draw transparent box for every filled space in the tile
    tex = "tile/transparent_red.png" if _tile.height > 6 else "tile/transparent.png"
    for i in range(len(_tile.array)):
        for j in range(len(_tile.array[i])):
            if _tile.array[i][j]:
                x = (_tile.pos[1] + j) * tile_size
                y = _tile.height + tile_size / 2
                z = (_tile.pos[0] + i) * tile_size
                pos = (x, y, z)
                o3d.box(tex, pos, tile_size)

def draw_floor(_floor, texture ="floor.png"):
    h = tile_size * len(_floor.array[0])
    r = tile_size * len(_floor.array[0]) - tile_size / 2
    o3d.texture(texture, aabb((r,0,r), (r,0,-tile_size / 2), (-tile_size / 2,0,r), (-tile_size / 2,0,-tile_size / 2)), h)


def next():
    global draw_list_2d, draw_list_3d
    glEnable(GL_DEPTH_TEST)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    # set up 3d perspective
    glLoadIdentity()
    glLoadMatrixf(commons.camera.view_matrix().T)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # draw in 3d space
    for func, _args in draw_list_3d:
        args = [_args[key] for key in inspect.signature(func).parameters.keys() if key in _args]
        func(*args)

    draw_list_3d.clear()

    glDisable(GL_DEPTH_TEST)

    # set up 2d perspective
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, *pygame.display.get_window_size(), 0)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    # draw in 2d space
    for func, _args in draw_list_2d:
        args = [_args[key] for key in inspect.signature(func).parameters.keys() if key in _args]
        func(*args)

    draw_list_2d.clear()

    # reset gl states and flip layout
    glDisable(GL_BLEND)
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    glPopMatrix()

    pygame.display.flip()

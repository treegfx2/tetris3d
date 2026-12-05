import sdk.io

camera = None
textureManager = None
logger = sdk.io.logger("run/latest.log")
config = sdk.io.config(
    "run/config.json",
    {"resolution": (500, 500), "tooltips": True, "highscore": 0}
)
fov = 60
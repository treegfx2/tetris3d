## tetris3d
3D implementation of tetris x block blast concepts in python

### libraries used
- pyopengl (rendering backend)
- pygame (eventing & window/input management)
- pillow (texture rendering/loading helper)
- numpy (numbers, basically)

### features
- screen manager
- render helper layer over opengl

### background
this project came to life for a cs assignment in 2023. we were told to develop a simple game in python, could be anything. i had wanted to do some stuff with rendering in opengl as well for a while, so i'd settled for this project. 

i'm currently picking this project up again, mostly due to wanting to publish it as resume entry. i'm in the middle of rewriting most of the code, as i haven't worked on this for a while now and much of the code was not updated after this was handed in (basically none in the sdk/render subdirectory).

ai usage is clearly marked in code comments. the only place where that's the case is the camera (sdk/render/camera.py)

### setup
- python needs to be installed
- i'm using version 3.13 (python --version)

1. clone repo:
  ```bash
  git clone https://github.com/treegfx2/tetris3d.git
  cd tetris
  ```
2. create virtual environment:
  ```bash
  python -m venv .venv
  source .venv/bin/activate
  ```
3. install requirements:
  ```bash
  pip install -r requirements.txt
  ```
4. run
  ```bash
  python main.py
  ```

from json import JSONDecodeError

from pathlib import Path


class logger:
    def __init__(self, path:str):
        self.path = path
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).touch(exist_ok=True)

    def clear(self):
        f = open(self.path, "w")
        f.write("")
        f.close()

    def warn(self, msg: str):
        print(f"[WARN] {msg}")
        with open(self.path, "a") as f:
            f.write(f"[WARN] {msg}\n")

    def fatal(self, msg: str):
        print(f"[FATAL] {msg}")
        with open(self.path, "a") as f:
            f.write(f"[FATAL] {msg}\n")

        exit(0)

    def info(self, msg: str):
        print(f"[INFO] {msg}")
        with open(self.path, "a") as f:
            f.write(f"[INFO] {msg}\n")

    def debug(self, msg: str):
        print(f"[DEBUG] {msg}")
        with open(self.path, "a") as f:
            f.write(f"[DEBUG] {msg}\n")

import json

class config:
    def set(self, key:str, value):
        self.current[key] = value

    def get(self, key:str):
        return self.current[key]

    def save(self):
        try:
            with open(self.path, "w") as f:
                f.write(json.dumps(self.current))
        except Exception as e:
            print(e)

    def load(self):
        try:
            with open(self.path, "r") as f:
                self.current = json.load(f)
        except Exception as e:
            print(e)

    def __init__(self, path:str, defaults):
        from commons import logger as l
        self.current = {}
        self.path = path

        try:
            Path(path).parent.mkdir(parents=True, exist_ok=True)
            Path(path).touch(exist_ok=False)
        except FileExistsError:
            self.load()
            if self.ensure(defaults):
                return
            else:
                l.warn("config file incomplete or corrupt; using defaults")
        except Exception as e:
            l.warn(f"exception loading config file: {str(e)}")

        self.current = defaults
        self.save()

    def ensure(self, keys:str) -> bool:
        try:
            with open(self.path, "r") as f:
                file = json.load(f)
                # try lookup each key
                _ = [file[key] for key in keys]
            return True
        except JSONDecodeError:
            from commons import logger as l
            l.warn("config file could not be parsed")
            return False
        except KeyError:
            from commons import logger as l
            return False

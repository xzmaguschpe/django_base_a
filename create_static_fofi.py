from pathlib import Path
import sys


# weiterntwickl
#argparse
#templates
#vorlagen
#Django-Management-Command



# File in Projektverzeichnis 
BASE_DIR = Path(__file__).resolve().parent

# App-Name als Argument oder Standard
APP = sys.argv[1] if len(sys.argv) > 1 else 'xzapp'

APPS_DIR = BASE_DIR / "apps"
APP_DIR = APPS_DIR / APP


def create_dirs(*dirs):
    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)


def create_files(*files):
    for f in files:
        f.touch(exist_ok=True)









# Projekt
# -------------------------

create_dirs(

 
    BASE_DIR / "static" / "css",
    BASE_DIR / "static" / "js",
    BASE_DIR / "static" / "images",
)

create_files(

    BASE_DIR / "static" / "css" / "style.css",
    BASE_DIR / "static" / "js" / "main.js",
)

# App
# -------------------------

create_dirs(
    BASE_DIR / APP / "static" / APP / "css",
    BASE_DIR / APP / "static" / APP / "js",
    BASE_DIR / APP / "static" / APP / "images",
)

create_files(
    BASE_DIR / APP / "static" / APP / "css" / f"{APP}.css",
    BASE_DIR / APP / "static" / APP / "js" / f"{APP}.js",
)
from pathlib import Path
import os

APP_NAME = "SOC RESOURCE HUB"
VERSION = "0.6"
DEVELOPER = "ADEENA ALI"

# Consistent dark SOC interface palette
BG = "#080D14"
SIDEBAR = "#0D1520"
PANEL = "#111C2A"
CARD = "#142234"
BORDER = "#24364A"
BLUE = "#2589FF"
BLUE_HOVER = "#176FD1"
BLUE_PALE = "#1B3650"
GREEN = "#20C997"
PURPLE = "#A78BFA"
RED = "#F87171"
AMBER = "#F0B45D"
TEXT = "#EAF2FC"
MUTED = "#8FA3BA"
WHITE = "#FFFFFF"

BASE_DIR = Path(os.getenv("APPDATA") or Path.home()) / "SOC_Resource_Hub"
DATA_FILE = BASE_DIR / "soc_resource_hub_data.json"

import easyminecraft
import os
import sys
from tkinter import messagebox
from pathlib import Path
BASE_DIR = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
parent = os.path.dirname(os.path.abspath(__file__))
v125folder = os.path.join(parent, "game")
dedicatedfolder = os.path.join(parent, "dedicated")
if not os.path.exists(v125folder):
    os.makedirs(v125folder)
ask = messagebox.askokcancel("Nostalgia Launcher", "Click at ok to run game, click at cancel to run dedicated server, click at X to cancel and click at no to confirm cancel")
if ask:
    print("Running Client 1.2.5...")
    easyminecraft.runminecraft(None, "1.2.5", "vanila", input("Username> "), v125folder)
else:
    ask = messagebox.askyesno("Nostalgia Launcher", "Run dedicated server?")
    if ask:
        print("Running Dedicated 1.2.5...")
        easyminecraft.rundedicated(None, "1.2.5", dedicatedfolder, "vanila", "4G")
    else:
        print("Goodbye!")
        sys.exit(0)

import os
from getpass import getpass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
LOG_FILE = ROOT / "logs" / "lab5.log"

DATA.mkdir(exist_ok=True)
(DATA / "reports").mkdir(exist_ok=True)
LOG_FILE.parent.mkdir(exist_ok=True)

def log(msg):
    print(msg)
    with open(LOG_FILE, "a") as f:
        f.write(msg + "\n")

def get_credentials():
    host = os.getenv("C8K_HOST") or input("Host: ")
    user = os.getenv("C8K_USER") or input("Username: ")
    password = os.getenv("C8K_PASS") or getpass("Password: ")
    return host, user, password

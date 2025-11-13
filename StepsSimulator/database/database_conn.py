import sqlite3
from pathlib import Path

DB_PATH = r"C:\Users\Nikola\StepsProject\StepsSimulator\database\main.db"

def get_connection():
    return sqlite3.connect(DB_PATH)
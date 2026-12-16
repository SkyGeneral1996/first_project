from pathlib import Path
import os
from dotenv import load_dotenv

def print_author():
    load_dotenv(Path(__file__).resolve().parents[1] / ".env")
    author = os.getenv("AUTHOR")
    print(f"Автор проекта: {author}")

if __name__ == "__main__":
    print_author()
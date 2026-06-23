from pathlib import Path

WORK = Path(__file__).parent
IN_DIR, OUT_DIR = WORK / "input", WORK / "output"

if __name__ == "__main__":
    IN_DIR.mkdir(exist_ok=True)
    OUT_DIR.mkdir(exist_ok=True)
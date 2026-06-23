from pathlib import Path
from step_2_1 import WORK_DIR

def get_total_filesize(base_dir:Path, pattern="*") -> int:
    total_bytes = 0
    full_path: Path
    for full_path in base_dir.glob(pattern):
        if full_path.is_file():
            total_bytes += full_path.stat().st_size
    return total_bytes
    

if __name__ == "__main__":
    base_dir = WORK_DIR
    file_size = get_total_filesize(base_dir, pattern="*")
    print(f"{base_dir.as_posix()=}, {file_size=}")
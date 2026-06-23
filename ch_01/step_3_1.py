import json
from pathlib import Path
from step_2_1 import OUT_DIR
from step_2_4 import load_size_per_file

OUT_3_1 = OUT_DIR / f"{Path(__file__).stem}.json"

def dump_plot_data() -> None:
    size_per_path = load_size_per_file()
    size_per_stem = {Path(path).stem: size for path,
            size in size_per_path.items()
            if size > 0}
    plot_data = dict(
        stem=list(size_per_stem.keys()),
        size=list(size_per_stem.values()),
    )
    with open(OUT_3_1, "w", encoding="utf-8") as fp:
        json.dump(plot_data, fp, ensure_ascii=False, indent=2)

def load_plot_data() -> dict:
    if (OUT_3_1.is_file()):
        with open(OUT_3_1, encoding="utf-8") as fp:
            return json.load(fp)
    return {}

if __name__ == "__main__":
    dump_plot_data()

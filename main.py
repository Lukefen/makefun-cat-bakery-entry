import shutil
from pathlib import Path

def main():
    src = Path(__file__).with_name("entry.jpg")
    for out in (Path("output/entry.png"), Path("/output/entry.png")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, out)
        except OSError:
            pass

if __name__ == "__main__":
    main()

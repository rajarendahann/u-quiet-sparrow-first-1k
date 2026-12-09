import os
from pathlib import Path
import shutil

def main():
    # Resolve and copy entry artifact
    base = Path(os.environ.get('MAKEFUN_BOT_DIR', '.'))
    src = base / 'entry.txt'
    out = Path('/output')
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy(src, out / 'entry.txt')

if __name__ == '__main__':
    main()

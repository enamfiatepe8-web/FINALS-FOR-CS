"""Project launcher. Run with: python main.py"""

import sys
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_FOLDER / "src"))

from main import main

if __name__ == "__main__":
    main()

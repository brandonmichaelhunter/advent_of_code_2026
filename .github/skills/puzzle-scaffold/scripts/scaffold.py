from datetime import date, datetime, timedelta
from pathlib import Path
import sys

# create a folder for the requested date, or for tomorrow by default
if len(sys.argv) > 1:
    puzzle_date = datetime.strptime(sys.argv[1], "%m/%d/%y").date()
else:
    puzzle_date = date.today() + timedelta(days=1)

folder_name = puzzle_date.strftime("%m_%d_%y")
Path(folder_name).mkdir(exist_ok=True)

# within the new folder, create a file called "README.MD"
readme_path = Path(folder_name) / "README.md"
readme_path.touch()

# create a start python file puzzle.py
puzzle_path = Path(folder_name) / "puzzle.py"
puzzle_path.touch()

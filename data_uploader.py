import json
from pathlib import Path

def upload_file(path=None):
    if path is None:
        path = input("Enter the path to your JSON file: ").strip().strip('"\'')
    file_path = Path(path).expanduser()

    try: 
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e}")

data = upload_file()
print(data)


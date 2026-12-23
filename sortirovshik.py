# python sortirovshik.py "C:\Users\artem\OneDrive\Рабочий стол\Артём"
# python sortirovshik.py "C:\Users\artem\OneDrive\Рабочий стол\Артём" --delete-days 30
import argparse
import os
import shutil
import time
from pathlib import Path

categories = {
    "documents": {".txt", ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".odt", ".rtf", ".csv"},
    "videos": {".mp4", ".avi", ".mkv", ".mov", ".wmv", ".webm"},
    "images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg", ".tiff"},
    "archives": {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"},
}

parser = argparse.ArgumentParser(description="Сортирует файлы в указанной папке.")
parser.add_argument("folder", type=Path, help="Путь к папке")
parser.add_argument("--delete-days", type=int, help="Удалить файлы, к которым не обращались больше указанного числа дней")
args = parser.parse_args()

log_path = args.folder / "cleanup_log.txt"
now = time.time()

with log_path.open("a", encoding="utf-8") as log:
    for file in list(args.folder.iterdir()):
        if not file.is_file() or file == log_path:
            continue

        if args.delete_days is not None and now - os.path.getatime(file) > args.delete_days * 86400:
            file.unlink()
            log.write(f"Удалён: {file.name}\n")
            continue

        for category, extensions in categories.items():
            if file.suffix.lower() in extensions:
                destination = args.folder / category
                destination.mkdir(exist_ok=True)
                shutil.move(file, destination)
                log.write(f"Перемещён: {file.name} -> {category}/{file.name}\n")
                break

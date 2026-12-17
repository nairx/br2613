from pathlib import Path
import shutil
folder = Path(".")
categories = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".txt", ".docx",".doc"],
    "Excel": [".xlsx", ".xls", ".csv"]
}
for category, extensions in categories.items():
    target_folder = folder / category
    target_folder.mkdir(exist_ok=True)
    for file in folder.iterdir():
        if file.is_file() and file.suffix.lower() in extensions:
            shutil.move(
                str(file),
                str(target_folder / file.name)
            )
print("Files organized successfully!")

"""Extra feature: let users attach an image to a chat session."""
from pathlib import Path
import shutil

SUPPORTED_IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".gif", ".webp"}


def select_image_file():
    """Open a file picker and return the selected image path, or None."""
    try:
        import tkinter as tk
        from tkinter import filedialog
        window = tk.Tk()
        window.withdraw()
        try:
            selected = filedialog.askopenfilename(
                title="Choose a picture to upload",
                filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif *.webp"), ("All files", "*.*")],
            )
        finally:
            window.destroy()
        return Path(selected) if selected else None
    except (ImportError, RuntimeError):
        print("The picture picker is unavailable on this computer.")
        manual_path = input("Enter the full path to your picture (or press Enter to cancel): ").strip()
        return Path(manual_path).expanduser() if manual_path else None


def save_uploaded_image(image_path, uploads_folder):
    """Validate and copy an image into uploads_folder; return its saved path."""
    source = Path(image_path).expanduser()
    if not source.exists() or not source.is_file():
        raise FileNotFoundError("The selected picture could not be found.")
    if source.suffix.lower() not in SUPPORTED_IMAGE_TYPES:
        raise ValueError("Please choose a PNG, JPG, JPEG, GIF, or WEBP image.")
    destination_folder = Path(uploads_folder)
    destination_folder.mkdir(parents=True, exist_ok=True)
    destination = destination_folder / source.name
    counter = 1
    while destination.exists():
        destination = destination_folder / f"{source.stem}_{counter}{source.suffix}"
        counter += 1
    shutil.copy2(source, destination)
    return destination

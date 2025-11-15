import os
from PIL import Image

def lazy_load_images(folder_path):
    # List all image files
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
            image_path = os.path.join(folder_path, filename)
            img = Image.open(image_path)   # Load image lazily
            yield img, filename            # Return both image and name


# ------------- Using the lazy loader -------------
folder = "images_folder"   # Replace with your folder name

for img, name in lazy_load_images(folder):
    print(f"Displaying: {name}")
    img.show()             # Display image

    input("Press Enter to load next image...")  # Pause
    img.close()            # Free memory after viewing



import os
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt 


def ft_load(path: str) -> np.ndarray:
    """Load an image from the given path and return it as a numpy array."""
    try:
        if not isinstance(path, str):
            raise TypeError("Path must be a string.")
        if not path.lower().endswith(('.jpg', '.jpeg')):
            raise ValueError("The file name must with a .jpg or .jpeg extension.")
        if not os.path.isfile(path):
            raise FileNotFoundError(f"The file at {path} was not found.")

        with Image.open(path) as img: 
            if img.format != "JPEG":
                raise TypeError("The file is not a valid JPEG image.")
            pixels = np.array(img.convert("RGB"))
        print(f"The shape of image is: { pixels.shape }")
        print(pixels)
        plt.imshow(pixels)
        plt.axis('off')
        plt.title("Figure VIII.1: Original",y =-0.1)
        plt.show()
        return pixels
    except Exception as e:
        print(f"Error: {e}")
        return np.array([])



def main():
    """Test ft_load with valid and invalid input."""
    print(ft_load("landscape.jpg"))
    print("next test/n")
    print(ft_load("landscape.png"))
    print("next test/n")
    print(ft_load("nonexistent.jpg"))
    print("next test/n")
    print(ft_load(123))
    print("next test/n")
    print(ft_load("invalid_file.txt"))
    print("next test/n")
    print(ft_load("invalid_image.jpg"))
    print("next test/n")
    print(ft_load("animal.jpeg"))
    print("next test/n")
    print(ft_load("png_photo.jpg"))
    print("next test/n")
    print(ft_load("png_photo.png"))


if __name__ == "__main__":
    main()
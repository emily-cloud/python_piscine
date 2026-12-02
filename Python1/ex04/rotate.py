
from load_image import ft_load

import numpy as np
import matplotlib.pyplot as plt


def ft_transpose(image: np.ndarray) -> np.ndarray:
    """Transpose the image."""
    rows=image.shape[0]
    cols=image.shape[1]
    result = []
    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(image[i][j])
        result.append(new_row)
    return result
   

def ft_rotate(image: np.ndarray, x: int, y: int, size: int) -> np.ndarray:
    """Rotate 90 degrees the image by the given factor."""
    try:
        if( not isinstance(image, np.ndarray) or image.ndim != 3 or image.shape[2] != 3):
                    raise TypeError("Image must be a 3D numpy array with 3 channels (RGB).")
        if  y + size > image.shape[0] or x + size > image.shape[1]:
            raise ValueError("Zoom area exceeds image dimensions.")
        if not isinstance(x, int) or not isinstance(y, int) or not isinstance(size, int):
            raise TypeError("x, y, and size must be integers.")
        if size <= 0 or x < 0 or y < 0:
            raise ValueError("x, y, and size must be non-negative integers.")
        crop = image[y:y + size, x:x + size]
        zoomed_image = crop.mean(axis=2, keepdims= False).astype(np.uint8) #set the keepdims to false,  image will be 2D, set to true, image will be 3D with 1 channel
        print(f"The shape of image is: {zoomed_image.shape + (1,)} or {zoomed_image.shape}")
        print(zoomed_image.reshape(zoomed_image.shape[0], zoomed_image.shape[1], 1))
        rotated_image = ft_transpose(zoomed_image)  # Rotate the image 90 degrees counter-clockwise
        return rotated_image
    except Exception as e:
        print(f"Error: {e}")
        return np.array([])
    
def main():
    #image = ft_load("png_photo.jpg")
    #image = ft_load("landscape.jpg")
    image = ft_load("animal.jpeg")
    if image.size > 0:
        rotated_image = ft_rotate(image, 450, 100, 400)
        rotated_image = np.array(rotated_image)  # Convert the list to a numpy array
        print(f"New shape after transpose: {rotated_image.shape} ")
        print(rotated_image)
        plt.imshow(rotated_image, cmap='gray')  # Display the zoomed image in grayscale
        plt.show()


if __name__ == "__main__":
    main()
import numpy as np
from numpy import array
import matplotlib.pyplot as plt

def ft_invert(array) -> array:
    """Inverts the color of the image received."""
    inverted = 255 - array
    plt.imshow(inverted)
    plt.axis('off')
    plt.title("Figure VIII.2: Invert",y =-0.1)
    plt.show()
    return inverted


def ft_red(array) -> array:
    """Applies a red filter to the image received."""
    red_filter = array.copy()
    red_filter[:, :, 1] = 0  # Set green channel to 0
    red_filter[:, :, 2] = 0  # Set blue channel to 0
    plt.imshow(red_filter)
    plt.axis('off')
    plt.title("Figure VIII.3: Red",y =-0.1)
    plt.show()
    return red_filter


def ft_green(array) -> array:
    """Applies a green filter to the image received."""
    green_filter = array.copy()
    green_filter[:, :, 0] = 0  # Set red channel to 0
    green_filter[:, :, 2] = 0  # Set blue channel to 0
    plt.imshow(green_filter)
    plt.axis('off')
    plt.title("Figure VIII.4: Green",y =-0.1)
    plt.show()
    return green_filter


def ft_blue(array) -> array:
    """Applies a blue filter to the image received."""
    blue_filter = array.copy()
    blue_filter[:, :, 0] = 0  # Set red channel to 0
    blue_filter[:, :, 1] = 0  # Set green channel to 0
    plt.imshow(blue_filter)
    plt.axis('off')
    plt.title("Figure VIII.5: Blue",y =-0.1)
    plt.show()
    return blue_filter


def ft_grey(array) -> array:
    """Converts the image received to grayscale."""
    grey_filter = array.copy()
    grey_filter[:, :, :] = np.mean(array, axis=2, keepdims=True).astype(np.uint8)
    plt.imshow(grey_filter)
    plt.axis('off')
    plt.title("Figure VIII.6: Grey",y =-0.1)
    plt.show()
    return grey_filter

import numpy as np

def slice_me(family: list, start: int, end: int) -> list:
    """Return a slice of the family list from start to end indices.
    If input is a invalid 2D array, raise a TypeError."""

    try:
        if not isinstance(family, list):
            raise TypeError("Family must be a list.")
        for row in family:
            for value in row:
                if isinstance(value, (list, tuple, np.ndarray)):
                    raise TypeError("Family must be a 2D array of numbers, not deeper nested structures.")
            if not isinstance(row, list):
                raise TypeError("Each row in family must be a list.")
            if len(row) != len(family[0]):
                raise ValueError("All rows in family must have the same length.")
        if not isinstance(start, int) or not isinstance(end, int):
            raise TypeError("Start and end must be integers.")
        if family[start:end] == []:
            raise ValueError("The slice is empty. Please check the start and end indices.")
    except (TypeError, ValueError) as e:
        print(f"Error: {e}")
        return []
    
    new_family = family[start:end]
    print(f"My shape is : {np.shape(family)}")
    print(f"My new shape is : {np.shape(new_family)}")
    return family[start:end]


def main():
    """Test slice_me with valid and invalid input."""
    family = [["A", "B"],
              ["C", "C"],
              ["d", "s"],
              ["q", "w"]]

    print(slice_me(family, 0, 2))
    print(slice_me(family, 1, -2))
    print(slice_me(family, 0, 0))
    print(slice_me(family, 0, 4))
    print(slice_me([["A", "B"], ["q", "w"]], 0, 1))
    print(slice_me(family, "0", 2))
    


if __name__ == "__main__":
    main()
            
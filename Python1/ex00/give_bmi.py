
import numpy as np


def give_bmi(height: list[int | float], weight:
             list[int | float]) -> list[int | float]:
    """Return a list of BMI values from height and weight lists."""
    
    try:
        if len(height) == 0 or len(weight) == 0:
            raise ValueError("Height and weight lists cannot be empty.")
        if len(height) != len(weight):
            raise ValueError("Height and weight lists must be of the same length.")
        for value in height:
            if isinstance(value, bool) or not isinstance(value, (float, int)):
                raise TypeError("Height values must be of type float or int.")
        for value in weight:
            if isinstance(value, bool) or not isinstance(value, (float, int)):
                raise TypeError("Weight values must be of type float or int.")
            
        height_array = np.array(height)
        weight_array = np.array(weight)

        if np.any(height_array <= 0):
                raise ValueError("Height values must be greater than zero.")
        if np.any(weight_array <= 0):
                raise ValueError("Weight values must be greater than zero.")
    except (ValueError, TypeError) as e:
        print(f"Error: {e}")
        return []
    
    bmi = weight_array / (height_array ** 2)

    return bmi.tolist()



def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return a list of booleans: True if the BMI is above the limit."""
    try:
        if len(bmi) == 0:
            raise ValueError("BMI list cannot be empty.")
        for value in bmi:
            if isinstance(value, bool) or not isinstance(value, (float, int)):
                raise TypeError("BMI values must be of type float or int.")
        if isinstance(limit, bool) or not isinstance(limit, int):
            raise TypeError("Limit must be an int.")
    except Exception as e:
        print(f"Error: {e}")
        return []
    
    result: list[bool] = []
    for value in bmi:
        if value > limit:
            result.append(True)
        else:
            result.append(False)
    return result

def main():
    """Test give_bmi and apply_limit with valid and invalid input."""
    bmi = give_bmi([2.71, 1.15], [165.3, 38.4])
    print(bmi, type(bmi))
    print(apply_limit(bmi, 26))
    print(give_bmi([1.8, 1.7], [70]))
    print(apply_limit([22.5], "26"))


if __name__ == "__main__":
    main()

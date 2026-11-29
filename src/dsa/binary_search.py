# MODULE BY: EZRA FORTUNADO

import math

def binary_search(array, value):
    """
    Is a searching algorithm used in a sorted search space
    where the space is repeteadly divided into halves until
    it finds the target value.

    Args:
        array: the sorted area to conduct the search
        value: the value to be found in the search
    Returns:
        index: the index of the value in the search space
    """
    low = 0
    high = len(array) - 1

    while low <= high:
        mid = math.floor(low + (high - low) / 2)

        if array[mid] <= value:
            low = mid + 1

        elif array[mid] >= value:
            high = mid - 1

        if array[mid] == value:
            index = mid
            return index

    return None
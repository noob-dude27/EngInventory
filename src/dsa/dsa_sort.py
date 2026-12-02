# Module by: EZRA FORTUNADO

def partition(array, start, end):
    """
    Implemented using Lomuto Partitioning.
    The partition places elements smaller than the pivot to the left,
    while the larger ones move to the right.
    """
    pivot = array[end]
    i = start - 1
    for j in range(start, end):
        if array[j] <= pivot:
            i += 1
            temp = array[i]
            array[i] = array[j]
            array[j] = temp

    temp = array[i+1]
    array[i+1] = array[end]
    array[end] = temp

    return i+1

def quicksort(array, start, end):
    """
    Recursively partitions and sorts the array until it is fully sorted.
    """
    if (start < end):
        partition_index = partition(array,start,end)

        quicksort(array,start, partition_index-1)
        quicksort(array,partition_index+1, end)

# NOTE: This is the exposed interface. Use this when sorting arrays
def dsa_sort(array):
    """
    This is the project's sorting algorithm.
    The algorithm in question is a standard quicksort using Lomuto partitioning method.

    Args:
        array: any iterable array, instead of returning a newly-sorted array,
            it mutates the order of the original array.
    """
    start = 0
    end = len(array) - 1
    quicksort(array, start, end)
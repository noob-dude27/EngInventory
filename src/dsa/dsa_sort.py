# Module by: EZRA FORTUNADO

def partition(array, start, end, key, reverse):
    """
    Implemented using Lomuto Partitioning.
    The partition places elements smaller than the pivot to the left,
    while the larger ones move to the right.
    """
    pivot = array[end]
    i = start - 1
    for j in range(start, end):
        if key(array[j]) <= key(pivot) if reverse else (key(array[j]) <= key(pivot)):
            i += 1
            temp = array[i]
            array[i] = array[j]
            array[j] = temp

    temp = array[i+1]
    array[i+1] = array[end]
    array[end] = temp

    return i+1

def quicksort(array, start, end, key, reverse):
    """
    Recursively partitions and sorts the array until it is fully sorted.
    """
    if (start < end):
        partition_index = partition(array,start,end,key,reverse)

        quicksort(array,start, partition_index-1,key,reverse)
        quicksort(array,partition_index+1, end,key,reverse)

# NOTE: This is the exposed interface. Use this when sorting arrays
def dsa_sort(array, key=None, reverse=False):
    """
    This is the project's sorting algorithm.
    The algorithm in question is a standard quicksort using Lomuto partitioning method.

    Args:
        array: any iterable array, instead of returning a newly-sorted array,
            it mutates the order of the original array.
    """
    start = 0
    end = len(array) - 1
    if key is None:
        key = lambda item: item

    quicksort(array, start, end, key, reverse)
    return array
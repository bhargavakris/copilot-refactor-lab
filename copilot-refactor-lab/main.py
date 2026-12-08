"""Small examples of sorting and numeric sequence operations."""


def bubble_sort(arr):
    """Sort a list in place using the bubble sort algorithm.

    Args:
        arr (list): The values to sort. Values must support comparison with
            the ``>`` operator.

    Returns:
        list: The sorted input list.

    """
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers (iterable): Numeric values to square and sum.

    Returns:
        number: The sum of all squared values.

    """
    return sum(x ** 2 for x in numbers)
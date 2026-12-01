"""Insertion sort with operation counters."""
def insertion_sort(values):
    """Return (sorted copy, key comparisons, element shifts).

    A comparison is counted for each arr[j] versus key test. A shift is
    counted whenever an existing element is moved one position right.
    Placing key in its final position is not a shift.
    """
    arr = list(values)
    comparisons = shifts = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break
        arr[j + 1] = key
    return arr, comparisons, shifts

"""Merge sort comparison implementation."""
def merge_sort(values):
    arr = list(values)
    if len(arr) <= 1: return arr
    mid = len(arr)//2
    return _merge(merge_sort(arr[:mid]), merge_sort(arr[mid:]))

def _merge(left, right):
    out=[]; i=j=0
    while i<len(left) and j<len(right):
        if left[i] <= right[j]: out.append(left[i]); i+=1
        else: out.append(right[j]); j+=1
    out.extend(left[i:]); out.extend(right[j:])
    return out

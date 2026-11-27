def find_bound(arr: list[int], target: int, find_first: bool) -> int:
    left, right = 0, len(arr) - 1
    bound = -1

    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            bound = mid
            if find_first:
                right = mid - 1
            else:
                left = mid + 1
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return bound


def count_occurrences(arr: list[int], target: int) -> int:
    first = find_bound(arr, target, find_first=True)
    if first == -1:
        return 0
    last = find_bound(arr, target, find_first=False)
    return last - first + 1

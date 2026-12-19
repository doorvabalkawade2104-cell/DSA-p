def linear_search(arr, target):
    """Returns index of first match, or -1. Time: O(n), Space: O(1)."""
    for i, v in enumerate(arr):
        if v == target:
            return i
    return -1


def linear_search_all(arr, target):
    """Returns indices of every match."""
    return [i for i, v in enumerate(arr) if v == target]


if __name__ == "__main__":
    data = [64, 25, 12, 22, 11, 25]
    print("Array:", data)
    print("Search 22:", linear_search(data, 22))
    print("Search 99:", linear_search(data, 99))
    print("All indices of 25:", linear_search_all(data, 25))

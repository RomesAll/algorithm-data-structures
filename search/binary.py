def binary_search(array, value) -> int:
    left, right = 0, len(array) - 1
    while left <= right:
        mid = (left + right) // 2
        if array[mid] == value:
            return mid
        if array[mid] < value:
            left = mid + 1
        elif array[mid] > value:
            right = mid - 1
    return -1

print(binary_search([1,2,3,4,5,6], 2))
print(binary_search([1,2,3,4,5,6,6,7,9], 6))
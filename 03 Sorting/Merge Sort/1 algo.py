def display(arr):
    for x in arr:
        print(x, end=" ")
    print()


def merge(a, b):  # it is a stable sort
    res = []
    i = 0
    j = 0

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            res.append(a[i])
            i += 1
        else:
            res.append(b[j])
            j += 1

    # Append remaining elements
    while i < len(a):
        res.append(a[i])
        i += 1

    while j < len(b):
        res.append(b[j])
        j += 1

    return res


def mergesort(a):
    if len(a) <= 1:
        return a

    n1 = len(a) // 2

    # Slicing the array (equivalent to copying halves)
    left = a[:n1]
    right = a[n1:]

    # Recursive calls
    left = mergesort(left)
    right = mergesort(right)

    # Merge back and return the sorted array
    return merge(left, right)


def main():
    arr1 = [1, 2, 89, 8, 9]
    arr2 = [2, 6, 89, 75, 16, 78, 26, 78, 5, 89]

    # Sort each array
    arr1 = mergesort(arr1)
    arr2 = mergesort(arr2)

    # Merge the two sorted arrays
    res = merge(arr1, arr2)

    # Display the final merged result
    display(res)


if __name__ == "__main__":
    main()

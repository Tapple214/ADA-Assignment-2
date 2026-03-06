def heapify(A, n, i):
    largest = i
    left = 2*i + 1
    right = 2*i + 2

    if left < n and A[left] > A[largest]:
        largest = left

    if right < n and A[right] > A[largest]:
        largest = right

    if largest != i:
        A[i], A[largest] = A[largest], A[i]
        heapify(A, n, largest)


def heap_sort(A, p, r):
    n = r - p + 1

    # Build max heap
    for i in range(n//2 - 1, -1, -1):
        heapify(A, n, i)

    # Extract elements
    for i in range(n-1, 0, -1):
        A[0], A[i] = A[i], A[0]
        heapify(A, i, 0)


# Driver code
A = [10, 4, 3, 5, 1, 7]
p = 0
r = len(A) - 1

heap_sort(A, p, r)

print("Sorted array:", A)
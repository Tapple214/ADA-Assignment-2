import heapq

# Function to find the kth largest element using a min-heap
def kth_largest(A, k):

    # Step 1: Take the first k elements of the array
    # These will form our initial min-heap
    heap = A[:k]

    # Step 2: Convert the list into a min-heap
    # The smallest element will be at heap[0]
    heapq.heapify(heap)

    # Step 3: Traverse the remaining elements of the array
    for x in A[k:]:

        if x > heap[0]:
            heapq.heapreplace(heap, x)

    # Step 4: The root of the heap is the kth largest element
    return heap[0]


# Input array
A = [7,10,4,3,20,15]

# Value of k
k = 4

# Print sorted array for reference
sorted_array = sorted(A)
print("Sorted array:", sorted_array)

# Find kth largest element
result = kth_largest(A, k)

print("Kth largest element:", result)

# Sorted array: [3, 4, 7, 10, 15, 20]
# Kth largest element: 7 not 10 because we should be counting from the right
# 10 is 3rd largest
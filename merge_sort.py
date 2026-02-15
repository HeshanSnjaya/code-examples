"""
Merge Sort Algorithm Implementation
Time Complexity: O(n log n)
Space Complexity: O(n)
"""

def merge_sort(arr):
    """
    Sorts an array using the merge sort algorithm.
    Divides the array into halves, sorts them recursively, and merges them.
    """
    if len(arr) <= 1:
        return arr
    
    # Divide the array into two halves
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    
    # Recursively sort both halves
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)
    
    # Merge the sorted halves
    return merge(left_sorted, right_sorted)


def merge(left, right):
    """
    Merges two sorted arrays into one sorted array.
    """
    result = []
    i = j = 0
    
    # Compare elements from left and right arrays
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    # Append remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    
    return result


def merge_sort_inplace(arr, left=0, right=None):
    """
    In-place version of merge sort (still uses O(n) extra space for merging).
    """
    if right is None:
        right = len(arr) - 1
    
    if left < right:
        mid = (left + right) // 2
        
        # Sort first and second halves
        merge_sort_inplace(arr, left, mid)
        merge_sort_inplace(arr, mid + 1, right)
        
        # Merge the sorted halves
        merge_inplace(arr, left, mid, right)


def merge_inplace(arr, left, mid, right):
    """
    Merges two sorted subarrays arr[left:mid+1] and arr[mid+1:right+1].
    """
    # Create temporary arrays
    left_array = arr[left:mid + 1]
    right_array = arr[mid + 1:right + 1]
    
    i = j = 0
    k = left
    
    # Merge back into original array
    while i < len(left_array) and j < len(right_array):
        if left_array[i] <= right_array[j]:
            arr[k] = left_array[i]
            i += 1
        else:
            arr[k] = right_array[j]
            j += 1
        k += 1
    
    # Copy remaining elements
    while i < len(left_array):
        arr[k] = left_array[i]
        i += 1
        k += 1
    
    while j < len(right_array):
        arr[k] = right_array[j]
        j += 1
        k += 1


class MergeSorter:
    """
    Object-oriented implementation of merge sort with statistics tracking.
    """
    def __init__(self):
        self.comparisons = 0
        self.swaps = 0
    
    def sort(self, arr):
        """Sorts the array and tracks statistics."""
        self.comparisons = 0
        self.swaps = 0
        return self._merge_sort(arr)
    
    def _merge_sort(self, arr):
        """Internal recursive merge sort."""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = self._merge_sort(arr[:mid])
        right = self._merge_sort(arr[mid:])
        
        return self._merge(left, right)
    
    def _merge(self, left, right):
        """Internal merge with statistics."""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            self.comparisons += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                self.swaps += 1
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        
        return result
    
    def get_stats(self):
        """Returns sorting statistics."""
        return {
            'comparisons': self.comparisons,
            'swaps': self.swaps
        }


if __name__ == "__main__":
    # Test cases
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 8, 1, 9],
        [1, 2, 3, 4, 5],  # Already sorted
        [5, 4, 3, 2, 1],  # Reverse sorted
        [42],             # Single element
        []                # Empty array
    ]
    
    print("Merge Sort Algorithm Tests")
    print("=" * 50)
    
    for i, arr in enumerate(test_arrays, 1):
        original = arr.copy()
        sorted_arr = merge_sort(arr)
        print(f"\nTest {i}:")
        print(f"Original: {original}")
        print(f"Sorted:   {sorted_arr}")
    
    # Test with statistics
    print("\n" + "=" * 50)
    print("Sorting with Statistics:")
    sorter = MergeSorter()
    test_arr = [64, 34, 25, 12, 22, 11, 90]
    result = sorter.sort(test_arr)
    stats = sorter.get_stats()
    print(f"Array: {test_arr}")
    print(f"Sorted: {result}")
    print(f"Comparisons: {stats['comparisons']}")
    print(f"Swaps: {stats['swaps']}")

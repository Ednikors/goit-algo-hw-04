import timeit
import random

def insertion_sort(arr):
    """
    Sorts array using insertion sort algorithm.

    Parameters:
        arr(list): List to sort

    Returns:
        list: Sorted list
    """
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr):
    """
    Sorts array using merge sort algorithm.

    Parameters:
        arr(list): List to sort

    Returns:
        list: Sorted list
    """
    if len(arr) <= 1:
        return arr.copy()
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)


def merge(left, right):
    """
    Merges two sorted arrays into one sorted array.

    Parameters:
        left(list): First sorted list
        right(list): Second sorted list

    Returns:
        list: Merged sorted list
    """
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def timsort(arr):
    """
    Sorts array using Python's built-in Timsort (sorted function).

    Parameters:
        arr(list): List to sort

    Returns:
        list: Sorted list
    """
    return sorted(arr)


def generate_test_data(size, data_type="random"):
    """
    Generates test data for sorting algorithms.

    Parameters:
        size(int): Size of the array
        data_type(str): Type of data - 'random', 'sorted', 'reversed', 'partial'

    Returns:
        list: Generated test data
    """
    if data_type == "random":
        return [random.randint(0, size * 10) for _ in range(size)]
    elif data_type == "sorted":
        return list(range(size))
    elif data_type == "reversed":
        return list(range(size, 0, -1))
    elif data_type == "partial":
        # partially sorted: 80% sorted, 20% random
        arr = list(range(int(size * 0.8)))
        arr.extend([random.randint(0, size * 10) for _ in range(int(size * 0.2))])
        return arr
    return []


def measure_time(sort_func, data, number=5):
    """
    Measures execution time of sorting function.

    Parameters:
        sort_func(function): Sorting function to test
        data(list): Test data
        number(int): Number of repetitions for timing

    Returns:
        float: Average execution time in seconds
    """
    timer = timeit.Timer(lambda: sort_func(data))
    total_time = timer.timeit(number=number)
    return total_time / number


def run_comparison():
    """
    Runs comparison of sorting algorithms on different data sets.
    """
    # test sizes
    sizes = [100, 500, 1000, 5000, 10000]
    data_types = ["random", "sorted", "reversed", "partial"]
    
    algorithms = {
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Timsort (sorted)": timsort
    }
    
    print("=" * 80)
    print("COMPARISON OF SORTING ALGORITHMS")
    print("=" * 80)
    print()
    
    results = {}
    
    for data_type in data_types:
        print(f"\n{'=' * 80}")
        print(f"Data type: {data_type.upper()}")
        print("=" * 80)
        print(f"{'Size':<10} {'Insertion Sort':<20} {'Merge Sort':<20} {'Timsort':<20}")
        print("-" * 80)
        
        for size in sizes:
            test_data = generate_test_data(size, data_type)
            row_results = {}
            
            for name, func in algorithms.items():
                time_taken = measure_time(func, test_data)
                
                row_results[name] = time_taken
            
            print(f"{size:<10} {row_results.get('Insertion Sort', 0):<20.8f} "
                  f"{row_results.get('Merge Sort', 0):<20.8f} "
                  f"{row_results.get('Timsort (sorted)', 0):<20.8f}")
            
            results[(data_type, size)] = row_results
    
    print("\n" + "=" * 80)
    print("DETAILED ANALYSIS")
    print("=" * 80)
    
    # analysis for random data
    print("\n--- Random Data Analysis ---")
    for size in [1000, 5000, 10000]:
        if ("random", size) in results:
            r = results[("random", size)]
            insertion = r.get("Insertion Sort", float('inf'))
            merge = r.get("Merge Sort", 0)
            tim = r.get("Timsort (sorted)", 0)
            
            if insertion != float('inf') and tim > 0:
                print(f"Size {size}: Timsort is {insertion/tim:.1f}x faster than Insertion Sort")
            if merge > 0 and tim > 0:
                print(f"Size {size}: Timsort is {merge/tim:.1f}x faster than Merge Sort")
    
    print("\n" + "=" * 80)

if __name__ == "__main__":
    run_comparison()
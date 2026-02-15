"""
Greedy Algorithms - Activity Selection, Huffman Coding, and More
Demonstrates greedy choice principles and optimal substructure
"""

from heapq import heappush, heappop
from collections import defaultdict, Counter


def activity_selection(start_times, finish_times):
    """
    Activity Selection Problem - Greedy approach.
    Select maximum number of non-overlapping activities.
    
    Time Complexity: O(n log n)
    """
    # Combine and sort by finish time
    activities = list(zip(start_times, finish_times, range(len(start_times))))
    activities.sort(key=lambda x: x[1])
    
    selected = [activities[0]]
    last_finish = activities[0][1]
    
    for start, finish, idx in activities[1:]:
        if start >= last_finish:
            selected.append((start, finish, idx))
            last_finish = finish
    
    return selected


def fractional_knapsack(values, weights, capacity):
    """
    Fractional Knapsack Problem - Greedy approach.
    Items can be broken into fractions, unlike 0/1 knapsack.
    
    Time Complexity: O(n log n)
    """
    # Calculate value-to-weight ratio
    items = []
    for i in range(len(values)):
        items.append((values[i] / weights[i], values[i], weights[i], i))
    
    # Sort by ratio in descending order
    items.sort(reverse=True)
    
    total_value = 0.0
    remaining_capacity = capacity
    selected = []
    
    for ratio, value, weight, idx in items:
        if remaining_capacity >= weight:
            # Take whole item
            total_value += value
            remaining_capacity -= weight
            selected.append((idx, 1.0, value))  # (index, fraction, value)
        elif remaining_capacity > 0:
            # Take fraction of item
            fraction = remaining_capacity / weight
            total_value += value * fraction
            selected.append((idx, fraction, value * fraction))
            remaining_capacity = 0
            break
    
    return total_value, selected


def coin_change_greedy(coins, amount):
    """
    Coin Change - Greedy approach (works only for some coin systems).
    For US coins [1, 5, 10, 25], greedy gives optimal solution.
    
    Time Complexity: O(n)
    """
    coins = sorted(coins, reverse=True)
    result = []
    
    for coin in coins:
        count = amount // coin
        if count > 0:
            result.extend([coin] * count)
            amount -= coin * count
        if amount == 0:
            break
    
    return result if amount == 0 else []


def job_sequencing(jobs, deadlines, profits):
    """
    Job Sequencing with Deadlines - Greedy approach.
    Maximize total profit by selecting jobs.
    
    jobs: list of job IDs
    deadlines: list of deadlines
    profits: list of profits
    
    Time Complexity: O(n log n)
    """
    # Combine and sort by profit (descending)
    job_list = list(zip(jobs, deadlines, profits))
    job_list.sort(key=lambda x: x[2], reverse=True)
    
    max_deadline = max(deadlines)
    slots = [-1] * (max_deadline + 1)
    selected_jobs = []
    total_profit = 0
    
    for job, deadline, profit in job_list:
        # Find latest available slot before deadline
        for slot in range(min(deadline, max_deadline), 0, -1):
            if slots[slot] == -1:
                slots[slot] = job
                selected_jobs.append((job, slot, profit))
                total_profit += profit
                break
    
    return selected_jobs, total_profit


class HuffmanNode:
    """Node for Huffman tree."""
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
    
    def __lt__(self, other):
        return self.freq < other.freq


def huffman_encoding(text):
    """
    Huffman Coding - Greedy compression algorithm.
    Builds optimal prefix-free binary codes.
    
    Time Complexity: O(n log n)
    """
    if not text:
        return {}, ""
    
    # Calculate frequency
    frequency = Counter(text)
    
    # Build min heap
    heap = []
    for char, freq in frequency.items():
        heappush(heap, HuffmanNode(char, freq))
    
    # Build Huffman tree
    while len(heap) > 1:
        left = heappop(heap)
        right = heappop(heap)
        
        merged = HuffmanNode(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        
        heappush(heap, merged)
    
    # Generate codes
    root = heap[0]
    codes = {}
    
    def generate_codes(node, code=""):
        if node:
            if node.char is not None:
                codes[node.char] = code
            generate_codes(node.left, code + "0")
            generate_codes(node.right, code + "1")
    
    generate_codes(root)
    
    # Encode text
    encoded = "".join(codes[char] for char in text)
    
    return codes, encoded


def minimum_platforms(arrivals, departures):
    """
    Minimum Platforms Problem - Greedy approach.
    Find minimum platforms needed at a railway station.
    
    Time Complexity: O(n log n)
    """
    arrivals = sorted(arrivals)
    departures = sorted(departures)
    
    platforms_needed = 0
    max_platforms = 0
    i = j = 0
    
    while i < len(arrivals) and j < len(departures):
        if arrivals[i] <= departures[j]:
            platforms_needed += 1
            max_platforms = max(max_platforms, platforms_needed)
            i += 1
        else:
            platforms_needed -= 1
            j += 1
    
    return max_platforms


class IntervalScheduling:
    """
    Greedy interval scheduling algorithms.
    """
    @staticmethod
    def max_non_overlapping(intervals):
        """
        Maximum number of non-overlapping intervals.
        Greedy: always pick interval with earliest finish time.
        """
        if not intervals:
            return []
        
        # Sort by finish time
        intervals = sorted(intervals, key=lambda x: x[1])
        
        selected = [intervals[0]]
        last_finish = intervals[0][1]
        
        for start, finish in intervals[1:]:
            if start >= last_finish:
                selected.append((start, finish))
                last_finish = finish
        
        return selected
    
    @staticmethod
    def min_rooms_needed(intervals):
        """
        Minimum meeting rooms needed for given intervals.
        """
        if not intervals:
            return 0
        
        start_times = sorted([i[0] for i in intervals])
        end_times = sorted([i[1] for i in intervals])
        
        rooms = 0
        max_rooms = 0
        i = j = 0
        
        while i < len(start_times):
            if start_times[i] < end_times[j]:
                rooms += 1
                max_rooms = max(max_rooms, rooms)
                i += 1
            else:
                rooms -= 1
                j += 1
        
        return max_rooms


if __name__ == "__main__":
    print("Greedy Algorithms Examples")
    print("=" * 60)
    
    # Activity Selection
    print("\n1. Activity Selection:")
    start = [1, 3, 0, 5, 8, 5]
    finish = [2, 4, 6, 7, 9, 9]
    selected = activity_selection(start, finish)
    print(f"   Start times: {start}")
    print(f"   Finish times: {finish}")
    print(f"   Selected activities: {len(selected)}")
    for s, f, idx in selected:
        print(f"      Activity {idx}: ({s}, {f})")
    
    # Fractional Knapsack
    print("\n2. Fractional Knapsack:")
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    total_value, items = fractional_knapsack(values, weights, capacity)
    print(f"   Values: {values}")
    print(f"   Weights: {weights}")
    print(f"   Capacity: {capacity}")
    print(f"   Maximum value: {total_value:.2f}")
    
    # Coin Change
    print("\n3. Coin Change (Greedy):")
    coins = [1, 5, 10, 25]
    amount = 67
    result = coin_change_greedy(coins, amount)
    print(f"   Coins available: {coins}")
    print(f"   Amount: {amount}")
    print(f"   Coins used: {result}")
    print(f"   Total coins: {len(result)}")
    
    # Job Sequencing
    print("\n4. Job Sequencing with Deadlines:")
    jobs = ['A', 'B', 'C', 'D', 'E']
    deadlines = [2, 1, 2, 1, 3]
    profits = [100, 19, 27, 25, 15]
    selected, total = job_sequencing(jobs, deadlines, profits)
    print(f"   Jobs: {jobs}")
    print(f"   Deadlines: {deadlines}")
    print(f"   Profits: {profits}")
    print(f"   Selected jobs:")
    for job, slot, profit in selected:
        print(f"      Job {job} at time slot {slot} (profit: {profit})")
    print(f"   Total profit: {total}")
    
    # Huffman Coding
    print("\n5. Huffman Coding:")
    text = "hello world"
    codes, encoded = huffman_encoding(text)
    print(f"   Original text: '{text}'")
    print(f"   Character codes:")
    for char, code in sorted(codes.items()):
        print(f"      '{char}': {code}")
    print(f"   Encoded: {encoded}")
    print(f"   Compression: {len(text)*8} bits -> {len(encoded)} bits")
    
    # Minimum Platforms
    print("\n6. Minimum Railway Platforms:")
    arrivals = [900, 940, 950, 1100, 1500, 1800]
    departures = [910, 1200, 1120, 1130, 1900, 2000]
    platforms = minimum_platforms(arrivals, departures)
    print(f"   Arrivals: {arrivals}")
    print(f"   Departures: {departures}")
    print(f"   Minimum platforms needed: {platforms}")

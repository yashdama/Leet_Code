"""
Problem Statement: 
You are given an array, you need to sort it without using built in functions like
sort, sorted or any other data structures such as heap.
"""

"""Approaches:
1. Can we use selection sort --> Time complexity O(n**2) as you have to iterate over two
loops inner loop and outer loop, running minimum_index and swapping the least element.
2. Can we use bubble sort --> Time complexity O(n**2) as you have to iterate over two loops
inner and outer loop moving the greatest elements to the end.
3. Merge Sort --> Time Complexity O(n log n) as you have to divide the array until you have 
single element as list.
-- [34, 45, 57, 89] --> 
          first divide --> [34, 57] [89, 45] -->
          second divide --> [34], [57], [89], [45]

        Merge sorted individual lists --> [34, 57], [45, 89]
        Final merged sorted list --> [34, 45, 57, 89]
"""

# We go by merge sort which is Divide and Conquer alogorithm effective with strings input as well 

def sort_data(arr: list[str | int]) -> list[str | int]:
    # base case if the len of data is 0 or 1 return the data itself, already sorted
    if len(arr) <= 1:
        return arr
    # mid is calculated to divide the array into half
    mid = len(arr) // 2
    # we merge sorted left and right part
    return merge(sort_data(arr[:mid]), sort_data(arr[mid:]))

def merge(arr1:list[str | int], arr2:list[str | int]) -> list[str | int]:
    # we store the output in a merged list
    # i, j is initiated to 0 to keep track of list as we go from bottom to top the list
    # size increases from 1 to 2 to 4 to 8 and so on..
    merged = []
    i, j = 0, 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]: # since we need to sort from lowest to highest
            merged.append(arr1[i])
            i += 1
        else:
            merged.append(arr2[j])
            j += 1
    merged.extend(arr1[i:])
    merged.extend(arr2[j:])

    return merged

arr = [34, 57, 89, 45]

print(sort_data(arr)) # result = [34, 45, 57, 89]
    
from typing import List


def sort_words(words: List[str]) -> List[str]:
    quick_sort(words, 0, len(words))
    return words

def sort_numbers(numbers: List[int]) -> List[int]:
    quick_sort(numbers, 0, len(numbers))
    return numbers

def sort_decimals(numbers: List[float]) -> List[float]:
    quick_sort(numbers, 0, len(numbers))
    return numbers

def quick_sort(data, start, end):

    if start >= end:
        return
    
    index = start + (end - start) // 2
    pivot_value = data[index]
    data[index], data[end - 1] = data[end - 1], data[index]
    offset = 0

    i = start

    while i <= end - 2 - offset:
        if data[i] > pivot_value:
            j = end - 2 - offset
            data[i], data[j] = data[j], data[i]
            offset += 1
        else:
            i += 1
            
    pivot_index = end - 1 - offset
    data[pivot_index], data[end - 1] = data[end - 1], data[pivot_index]
            
    quick_sort(data, start, pivot_index)
    quick_sort(data, pivot_index + 1, end)


print(sort_words(["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"]))

print(sort_numbers([1, 5, 3, 2, 4, 11, 19, 9, 2, 5, 6, 7, 4, 2, 6]))

print(sort_decimals([3.14, 2.82, 6.433, 7.9, 21.555, 21.554]))
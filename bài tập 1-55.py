# A list is a container which holds comma-separated values (items or elements)
# between square brackets where items or elements need not all have the same
# type.
# 1. Write a Python program to sum all the items in a list.
numbers = [1, 2, 3, 4, 5]
total = sum(numbers)
print("1. Sum:",total)


# 2. Write a Python program to multiply all the items in a list.
numbers = [2, 3, 4]
result = 1
for num in numbers:
    result *= num
print("2. Product:",result)



# 3. Write a Python program to get the largest number from a list.

numbers = [3, 7, 2, 9, 1]
largest = max(numbers)
print("3. Largest:",largest)

# 4. Write a Python program to get the smallest number from a list.
numbers = [3, 7, 2, 9, 1]
smallest = min(numbers)
print("4. Smallest:",smallest)


# 5. Write a Python program to count the number of strings from a given list of
# strings. The string length is 2 or more and the first and last characters are the
# same.
# Sample List : ['abc', 'xyz', 'aba', '1221']
# Expected Result : 2
strings = ['abc', 'xyz', 'aba', '1221']
count = 0
for s in strings:
    if len(s) >= 2 and s[0] == s[-1]:
        count += 1
print("5. Matching strings:",count)



# 6. Write a Python program to get a list, sorted in increasing order by the last
# element in each tuple from a given list of non-empty tuples.
# Sample List : [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
# Expected Result : [(2, 1), (1, 2), (2, 3), (4, 4), (2, 5)]
tuples = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
sorted_tuples = sorted(tuples, key=lambda x: x[-1])
print("6. Sorted tuples:",sorted_tuples)

# 7. Write a Python program to remove duplicates from a list.
original_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = list(set(original_list))
print("7. No duplicates:",unique_list)


# 8. Write a Python program to check if a list is empty or not.
my_list = []
if not my_list:
    print("8.List is empty")
else:
    print("8.List is not empty")


# 9. Write a Python program to clone or copy a list.
original = [1, 2, 3]
cloned = original.copy()
print("9. Cloned list:",cloned)


# 10. Write a Python program to find the list of words that are longer than n from a
# given list of words.
words = ["apple", "cat", "dog", "elephant", "zebra"]
n = 4
long_words = [word for word in words if len(word) > n]
print("10. Long words: ",long_words)


# 11. Write a Python function that takes two lists and returns True if they have at
# least one common member.
def has_common_member(list1, list2):
    return any(item in list2 for item in list1)

list1 = [1, 2, 3, 4, 5]
list2 = [5, 6, 7, 8, 9]
print("11. Has common member:", has_common_member(list1, list2))


# 12. Write a Python program to print a specified list after removing the 0th, 4th
# and 5th elements.
# Sample List : ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
# Expected Output : ['Green', 'White', 'Black']
def remove_elements(lst):
    return [lst[i] for i in range(len(lst)) if i not in [0, 4, 5]]
sample_list = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
print("12.", remove_elements(sample_list))

# 13. Write a Python program to generate a 3*4*6 3D array whose each element is
# *.
def create_3d_array():
    return [[['*' for _ in range(6)] for _ in range(4)] for _ in range(3)]
print("13.", create_3d_array())

# 14. Write a Python program to print the numbers of a specified list after removing
# even numbers from it.
def remove_even_numbers(numbers):
    return [num for num in numbers if num % 2 != 0]
sample_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("14.", remove_even_numbers(sample_list))

# 15. Write a Python program to shuffle and print a specified list.
import random

def shuffle_list(lst):
    random.shuffle(lst)
    return lst

sample_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("15.", shuffle_list(sample_list))


# 16. Write a Python program to generate and print a list of the first and last 5
# elements where the values are square numbers between 1 and 30 (both
# included).
def get_squares():
    squares = [i*i for i in range(1, 31)]
    return squares[:5] + squares[-5:]

print("16.", get_squares())


# 17. Write a Python program to check if each number is prime in a given list of
# numbers. Return True if all numbers are prime otherwise False.
# Sample Data:
# ([0, 3, 4, 7, 9]) -> False
# ([3, 5, 7, 13]) -> True
# ([1, 5, 3]) -> False
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True
def all_primes(numbers):
    return all(is_prime(num) for num in numbers)
sample_data1 = [0, 3, 4, 7, 9]
sample_data2 = [3, 5, 7, 13]
sample_data3 = [1, 5, 3]
print("17.")
print("Sample 1:", all_primes(sample_data1))
print("Sample 2:", all_primes(sample_data2))
print("Sample 3:", all_primes(sample_data3))


# 18. Write a Python program to generate all permutations of a list in Python.
import itertools
def generate_permutations(lst):
    return list(itertools.permutations(lst))
sample_list = [1, 2, 3]
print("18.:", generate_permutations(sample_list))

# 19. Write a Python program to calculate the difference between the two lists.
def list_difference(list1, list2):
    return list(set(list1) - set(list2))
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
print("19.", list_difference(list1, list2))

# 20. Write a Python program to access the index of a list.
def access_index(lst):
    return [f"{index}: {value}" for index, value in enumerate(lst)]
sample_list = ['Red', 'Green', 'White', 'Black']
print("20.", access_index(sample_list))


# 21. Write a Python program to convert a list of characters into a string.
def char_list_to_string(char_list):
    return ''.join(char_list)
sample_chars = ['P', 'y', 't', 'h', 'o', 'n']
print("21.", char_list_to_string(sample_chars))

# 22. Write a Python program to find the index of an item in a specified list.
def find_index(lst, item):
    try:
        return lst.index(item)
    except ValueError:
        return -1
sample_list = ['Red', 'Green', 'White', 'Black']
print("22.", find_index(sample_list, 'White'))


# 23. Write a Python program to flatten a shallow list.
def flatten_list(nested_list):
    return [item for sublist in nested_list for item in sublist]
sample_list = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
print("23.", flatten_list(sample_list))



# 24. Write a Python program to append a list to the second list.
def append_list_to_another(list1, list2):
    return list2 + list1
list1 = [1, 2, 3]
list2 = [4, 5, 6]
print("24.", append_list_to_another(list1, list2))


# 25. Write a Python program to select an item randomly from a list.
import random
def random_select(lst):
    return random.choice(lst)
sample_list = ['Red', 'Green', 'White', 'Black', 'Pink']
print("25.", random_select(sample_list))

# 26. Write a Python program to check whether two lists are circularly identical.
def are_circular_identical(list1, list2):
    if len(list1) != len(list2):
        return False
    return any(list1 == list2[i:] + list2[:i] for i in range(len(list2)))
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 1, 2]
print("26.", are_circular_identical(list1, list2))

# 27. Write a Python program to find the second smallest number in a list.
def second_smallest(numbers):
    unique_sorted = sorted(set(numbers))
    return unique_sorted[1] if len(unique_sorted) > 1 else None
sample_list = [12, 13, 1, 34, 5, 1]
print("27.", second_smallest(sample_list))


# 28. Write a Python program to find the second largest number in a list.
def second_largest(numbers):
    unique_sorted = sorted(set(numbers), reverse=True)
    return unique_sorted[1] if len(unique_sorted) > 1 else None
sample_list = [12, 13, 1, 34, 5]
print("28.", second_largest(sample_list))

# 29. Write a Python program to get unique values from a list.
def get_unique_values(lst):
    return list(set(lst))
sample_list = [1, 2, 3, 1, 2, 'a', 'b', 'a']
print("29.", get_unique_values(sample_list))

# 30. Write a Python program to get the frequency of elements in a list.
from collections import Counter
def get_frequency(lst):
    return dict(Counter(lst))
sample_list = [1, 2, 3, 1, 2, 'a', 'b', 'a']
print("30.", get_frequency(sample_list))


# 31. Write a Python program to count the number of elements in a list within a
# specified range.
def count_in_range(numbers, min_val, max_val):
    return len([x for x in numbers if min_val <= x <= max_val])

numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
min_val, max_val = 25, 75
print("31.", count_in_range(numbers, min_val, max_val))


# 32. Write a Python program to check whether a list contains a sublist.
def contains_sublist(main_list, sublist):
    n = len(sublist)
    return any(sublist == main_list[i:i+n] for i in range(len(main_list)-n+1))
main_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
sublist = [4, 5, 6]
print("32.", contains_sublist(main_list, sublist))

# 33. Write a Python program to generate all sublists of a list.
def generate_sublists(input_list):
    return [input_list[i:j] for i in range(len(input_list))
                           for j in range(i+1, len(input_list)+1)]
sample_list = [1, 2, 3]
print("33.", generate_sublists(sample_list))


# 34. Write a Python program that uses the Sieve of Eratosthenes method to
# compute prime numbers up to a specified number.
# Note: In mathematics, the sieve of Eratosthenes, (Ancient Greek: κόσκινον
# Ἐρατοσθένους, kóskinon Eratosthénous) one of a number of prime number
# sieves, is a simple, ancient algorithm for finding all prime numbers up to any
# given limit.
def sieve_of_eratosthenes(n):
    sieve = [True] * (n+1)
    sieve[0:2] = [False, False]
    for i in range(2, int(n**0.5)+1):
        if sieve[i]:
            sieve[i*i:n+1:i] = [False] * len(sieve[i*i:n+1:i])
    return [i for i, is_prime in enumerate(sieve) if is_prime]
n = 30
print("34.", sieve_of_eratosthenes(n))


# 35. Write a Python program to create a list by concatenating a given list with a
# range from 1 to n.
# Sample list : ['p', 'q']
# n =5
# Sample Output : ['p1', 'q1', 'p2', 'q2', 'p3', 'q3', 'p4', 'q4', 'p5', 'q5']
def concatenate_list_range(items, n):
    return [f"{item}{i}" for i in range(1, n+1) for item in items]
items = ['p', 'q']
n = 5
print("35.", concatenate_list_range(items, n))


# 36. Write a Python program to get a variable with an identification number or
# string.
def get_variable_id(var):
    return id(var)
sample_var = "Python"
print("36.", get_variable_id(sample_var))


# 37. Write a Python program to find common items in two lists.
def find_common_elements(list1, list2):
    return list(set(list1) & set(list2))

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
print("37.", find_common_elements(list1, list2))

# 38. Write a Python program to change the position of every n-th value to the
# (n+1)th in a list.
# Sample list: [0,1,2,3,4,5]
# Expected Output: [1, 0, 3, 2, 5, 4]
def swap_every_other(lst):
    for i in range(0, len(lst)-1, 2):
        lst[i], lst[i+1] = lst[i+1], lst[i]
    return lst
sample_list = [0, 1, 2, 3, 4, 5]
print("38.", swap_every_other(sample_list))

# 39. Write a Python program to convert a list of multiple integers into a single
# integer.
# Sample list: [11, 33, 50]
# Expected Output: 113350
def list_to_int(numbers):
    return int(''.join(map(str, numbers)))
sample_list = [11, 33, 50]
print("39.", list_to_int(sample_list))

# 40. Write a Python program to split a list based on the first character of a word.
from collections import defaultdict
def group_by_first_letter(words):
    grouped = defaultdict(list)
    for word in words:
        grouped[word[0]].append(word)
    return dict(grouped)
sample_words = ['apple', 'banana', 'cherry', 'apricot', 'blueberry', 'cranberry']
print("40.", group_by_first_letter(sample_words))

# 41. Write a Python program to create multiple lists.
def create_multiple_lists():
    return [1, 2, 3], ['a', 'b', 'c'], [True, False]
list1, list2, list3 = create_multiple_lists()
print("41.")
print("List 1:", list1)
print("List 2:", list2)
print("List 3:", list3)


# 42. Write a Python program to find missing and additional values in two lists.
# Sample data : Missing values in second list: b,a,c
# Additional values in second list: g,h
def find_missing_additional(list1, list2):
    missing = set(list1) - set(list2)
    additional = set(list2) - set(list1)
    return missing, additional
list1 = ['a', 'b', 'c', 'd', 'e']
list2 = ['d', 'e', 'f', 'g', 'h']
missing, additional = find_missing_additional(list1, list2)
print("42.")
print("Missing values:", missing)
print("Additional values:", additional)


# 43. Write a Python program to split a list into different variables.
def split_list_to_variables(lst):
    return tuple(lst)
sample_list = ['Red', 'Green', 'Blue']
var1, var2, var3 = split_list_to_variables(sample_list)
print("43.")
print("var1:", var1)
print("var2:", var2)
print("var3:", var3)


# 44. Write a Python program to generate groups of five consecutive numbers in a
# list.
def generate_groups_of_five():
    return [[i, i+1, i+2, i+3, i+4] for i in range(1, 21, 5)]
print("44.", generate_groups_of_five())


# 45. Write a Python program to convert a pair of values into a sorted unique array.
def convert_pairs_to_sorted_array(pairs):
    return sorted(set(item for pair in pairs for item in pair))
sample_pairs = [(1, 2), (3, 4), (1, 3), (5, 6), (2, 4)]
print("45.", convert_pairs_to_sorted_array(sample_pairs))


# 46. Write a Python program to select the odd items from a list.
def select_odd_items(lst):
    return lst[::2]
sample_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("46.", select_odd_items(sample_list))



# 47. Write a Python program to insert an element before each element of a list.
def insert_before_each(lst, element):
    return [item for pair in [(element, x) for x in lst] for item in pair]

sample_list = ['Red', 'Green', 'Blue']
print("Câu 47:", insert_before_each(sample_list, 'Color'))


# 48. Write a Python program to print nested lists (each list on a new line) using
# the print() function.
def print_nested_lists(nested_list):
    for sublist in nested_list:
        print(sublist)
sample_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("48.")
print_nested_lists(sample_list)


# 49. Write a Python program to convert a list to a list of dictionaries.
# Sample lists: ["Black", "Red", "Maroon", "Yellow"], ["#000000", "#FF0000",
# "#800000", "#FFFF00"]
# Expected Output: [{'color_name': 'Black', 'color_code': '#000000'}, {'color_name':
# 'Red', 'color_code': '#FF0000'}, {'color_name': 'Maroon', 'color_code': '#800000'},
# {'color_name': 'Yellow', 'color_code': '#FFFF00'}]
def lists_to_dict_list(keys, values):
    return [{keys[0]: k, keys[1]: v} for k, v in zip(values[0], values[1])]

color_names = ["Black", "Red", "Maroon", "Yellow"]
color_codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]
print("49.", lists_to_dict_list(['color_name', 'color_code'], [color_names, color_codes]))


# 50. Write a Python program to sort a list of nested dictionaries.
def sort_nested_dicts(lst, key):
    return sorted(lst, key=lambda x: x[key])
sample_list = [
    {'name': 'John', 'age': 25, 'address': {'city': 'New York', 'zip': 10001}},
    {'name': 'Alice', 'age': 30, 'address': {'city': 'Chicago', 'zip': 60007}},
    {'name': 'Bob', 'age': 20, 'address': {'city': 'Los Angeles', 'zip': 90001}}
]
print("50.", sort_nested_dicts(sample_list, 'age'))



# 51. Write a Python program to split a list every Nth element.
# Sample list: ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n']
# Expected Output: [['a', 'd', 'g', 'j', 'm'], ['b', 'e', 'h', 'k', 'n'], ['c', 'f', 'i', 'l']]
def split_list_every_nth(lst, n):
    return [lst[i::n] for i in range(n)]
sample_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n']
result = split_list_every_nth(sample_list, 3)
print("51.", result)


# 52. Write a Python program to compute the difference between two lists.
# Sample data: ["red", "orange", "green", "blue", "white"], ["black", "yellow", "green",
# "blue"]
# Expected Output:
# Color1-Color2: ['white', 'orange', 'red']
# Color2-Color1: ['black', 'yellow']
def list_difference(list1, list2):
    diff1 = list(set(list1) - set(list2))
    diff2 = list(set(list2) - set(list1))
    return diff1, diff2
color1 = ["red", "orange", "green", "blue", "white"]
color2 = ["black", "yellow", "green", "blue"]
diff1, diff2 = list_difference(color1, color2)
print("52.")
print("Color1-Color2:", diff1)
print("Color2-Color1:", diff2)


# 53. Write a Python program to create a list with infinite elements.
def infinite_list_generator():
    n = 0
    while True:
        yield n
        n += 1
gen = infinite_list_generator()
first_10 = [next(gen) for _ in range(10)]
print("53.", first_10)


# 54. Write a Python program to concatenate elements of a list.
def concatenate_list_elements(lst):
    return ''.join(map(str, lst))
sample_list = ['Hello', ' ', 'World', '!', 123]
result = concatenate_list_elements(sample_list)
print("54.", result)


# 55. Write a Python program to remove key-value pairs from a list of dictionaries
def remove_key_from_dicts(lst_of_dicts, key_to_remove):
    return [{k: v for k, v in d.items() if k != key_to_remove} for d in lst_of_dicts]
sample_list = [
    {'name': 'John', 'age': 25, 'city': 'New York'},
    {'name': 'Alice', 'age': 30, 'city': 'Chicago'},
    {'name': 'Bob', 'age': 35, 'city': 'Los Angeles'}
]
result = remove_key_from_dicts(sample_list, 'age')
print("55.", result)
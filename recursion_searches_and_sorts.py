import sys
import random
sys.setrecursionlimit(2500) #overrides default recursion limit

def bubble_sort(lst): #O(n^2)
  length = len(lst) #take length of the list

  for i in range (0, length): #continously parses through the list
    for j in range (0, length - i - 1): #compares each list item to the adjacent one
      if lst[j] > lst[j + 1]: #if the current value is greater than the adjacent one, swap them
        lst[j], lst[j + 1] = lst[j + 1], lst[j]
  return lst #lists can be mutated without reassignment, therefore modifying the list that was passed into the function

def selection_sort(lst): #O(n^2)
  length = len(lst) #take the list's length
  
  for i in range(length):
    min_index = i #check each value and assume its the minimum value
    for j in range(i + 1, length): #check each value after it 
      if lst[j] < lst[min_index]:
        min_index = j #if that value is lower, it becomes the new lowest value
    lst[i], lst[min_index] = lst[min_index], lst[i] #we swap positions of the values

  return lst

def merge_sort(lst): #O(n * log(n))
  if len(lst) <= 1: #if the list has only one number, no need to sort!
    return lst

  midpoint = len(lst) // 2 #take the midpoint location of the list
  lower = merge_sort(lst[ :midpoint]) #create a new list utilizing the lower values of the midpoint, breaking it down to base case (a single item) and use recursion to sort it
  upper = merge_sort(lst[midpoint: ]) #create another list utilizing the upper values of the midpoint and use recursion to sort it
  result = [] #this list is a template to sort the list numbers
  i = 0 #this is a counter for the lower list
  j = 0 #this is a counter for the upper list
  while i < len(lower) and j < len(upper): #loop through each value i the lower list and compare it to the next unsorted value in the upper list
    if lower[i] < upper[j]:
      result.append(lower[i]) #if the lower value is less, it goes first and the counter for the lower list goes up
      i += 1
    else:
      result.append(upper[j]) #otherwise, the upper value goes first and its list counter goes up
      j += 1
  result.extend(lower[i: ]) #should either of the divided lists contribute all its values first, the remaining values in the other list, which are already sorted, are added to the end
  result.extend(upper[j: ])
  return result

def insertion_sort(lst): #O(n^2)
  for i in range(1, len(lst)): #immediately assume the first value is already sorted, and following values are not
    j = i #flexible alias of i to sort backwards
    while j > 0 and lst[j] < lst[j - 1]: #compares the value that is being sorted to the values that are already sorted
      lst[j - 1], lst[j] = lst[j], lst[j - 1] #continuously swap backward to place that value that is being sorted in its correct place
      j -= 1 #decrement j to continue moving backwards
  return lst

def linear_search(lst, value): #O(n)
  for item in lst: #check each value in the list and compare it to the desired value
    if item == value: #if one matches, then return true
      return True
  return False #if none of them match, then return false

def binary_search(lst, value, low = 0, high = None): #O(log(n)) the list must be sorted for binary to work
  high = len(lst) - 1 if high is None else high #if high does not already have a value, give it one
  midpoint = (low + high) // 2 #take the midpoint
  
  if low > high: #if lower is greater than high, no value was ever found so false
    return False
    
  if lst[midpoint] == value: #check if midpoint value is correct, return true and kill the loop
    return True
  elif lst[midpoint] < value: #if the midpoint is less than the value then do recursion while only dealing with values above the midpoint
    return binary_search(lst, value, midpoint + 1, high)
  elif lst[midpoint] > value: #if the midpoint is greater than the value then do recursion while only dealing with values below the midpoint
    return binary_search(lst, value, low, midpoint - 1)

factorial = lambda x: 1 if x <= 1 else x * factorial(x - 1) #anonymous function, return 1 if x is less than or equal to 1, or return the value of x multiplied by the value returned by computing the anonymous function with a parameter of one less than the current value of x
fibonacci = lambda x: 1 if x in (1, 2) else fibonacci(x - 1) + fibonacci(x - 2) #anonymous function, return 1 if x is 1 or 2, or return the sum of the values returned by computing the function with parameters of 1 and 2 less than x, respectively
collatz = lambda x: "1" if x == 1 else str(x) + " --> " + str(collatz(x // 2)) if not x % 2 else str(x) + " --> " + str((collatz(x * 3 + 1))) #anonymous function, return "x --> {following values of computer collatz conjecture until 1 is reached}"
        
lst = lambda length: [random.randrange(1, 78) for k in range(length)] #anonymous function, creates a list of length integers between 1 and 19
tactile = merge_sort(lst(2013)) #call the anonymous function to store a list in memory
result = "\n\n".join(map(str, map(collatz, tactile))) #create a string of each result attained by computing a desired function on modified values of the created list
print(binary_search(tactile, 573))

# 1.1 - What is the issue with the code provided above?
"""
The issue is caused by:
    arr[++n]
The variable n starts at 0 and is incremented before accessing the array.
This causes:
- arr[0] to be skipped
- the program to eventually try accessing arr[5]

However, the array only has indexes:
0 to 4

Accessing arr[5] is out of bounds and results in undefined behavior.
"""

# 1.2 - What output was printed?

"""
The output printed is:

12 14 16 18 garbage_value

The last value is unpredictable because arr[5] does not exist.
Different systems may print different values or even crash.
"""

# 1.3 - Fixed version of the code

arr = [10, 12, 14, 16, 18]

for i in range(5):
    print(arr[i], end=" ")
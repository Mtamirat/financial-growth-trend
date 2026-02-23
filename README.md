# Financial Growth Trend Analysis

# Problem
Given a sorted array of yearly financial growth percentages (including negative values), return a new array of squared values sorted in non-decreasing order.

# Approach
Two-pointer technique to achieve O(n) time complexity.



# Algorithm Explanation

Although the input array is sorted, squaring negative numbers changes their order. Instead of squaring and then sorting (which would take O(n log n) time), we use a two-pointer approach.
We compare values from both ends of the array, place the larger squared value at the end of a new result array, and move inward until complete.
This allows us to solve the problem in O(n) time with O(n) space.

# Flowchart
 Start
   ↓
Initialize left = 0, right = n-1
Initialize result array
   ↓
Compare abs(left) and abs(right)
   ↓
Insert larger square at current position
   ↓
Move corresponding pointer
   ↓
Repeat until left > right
   ↓
Return result

# Test Cases
Normal Cases
Mixed Negative and Positive Values
Input: [-5, -2, 0, 3, 10]
Output: [0, 4, 9, 25, 100]
Tests typical financial growth data with both declines and gains.
Different Value Distribution
Input: [-8, -3, 2, 4, 12]
Output: [4, 9, 16, 64, 144]
Ensures correct ordering after squaring larger magnitudes.
Balanced Growth Pattern
Input: [-4, -1, 0, 2, 5]
Output: [0, 1, 4, 16, 25]
Validates correct processing of evenly distributed values.

Edge Cases
Empty Array
Input: []
Output: []
Ensures the function handles no data gracefully.
Single Element
Input: [3]
Output: [9]
Confirms correct behavior with minimal input.
All Negative Values
Input: [-7, -3, -1]
Output: [1, 9, 49]
Verifies correct sorting when all values are negative.

# Time Complexity
O(n)

# Space Complexity
O(n)

# How to Run
python -m unittest test_growth.py

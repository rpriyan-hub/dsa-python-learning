# ============================================================
# File: lists_basics.py
# Topic: Lists in Python (we use lists as arrays in DSA)
# ============================================================

nums = [10, 20, 30, 40, 50]

print(nums[0])      # first element
print(nums[-1])     # last element (negative indexing)
print(nums[1:4])    # slicing → elements from index 1 to 3

# Common list operations
nums.append(60)         # add element at the end
nums.insert(0, 5)       # insert 5 at index 0
nums.pop()              # remove last element
nums.remove(20)         # remove the value 20

print(len(nums))        # length of list
print(30 in nums)       # check if 30 exists in list

# Looping through list
for num in nums:
    print(num)


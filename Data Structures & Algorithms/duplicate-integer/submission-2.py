# # # contains_duplicate
# # # Given an integer array nums, return true if any value appears more than once in the array, otherwise return false.
# #
# # Example 1:
# #
# # Input: nums = [1, 2, 3, 3]
# #
# # Output: true
# #
# # Example 2:
# #
# # Input: nums = [1, 2, 3, 4]
# #
# # Output: false
# # Constraints:
# #
# # 0 <= nums.length <= 10^5
# # -10^9 <= nums[i] <= 10^9
#
#
# # My solution:
# class Solution:
#     def hasDuplicate(self, nums: List[int]) -> bool:
#         array_vals = set()
#         for i in range(0, len(nums)):
#             if nums[i] in array_vals:
#                 return True
#             array_vals.add(nums[i])
#         return False
#
#
#
# ## Other Solutions:
#
# # Easiest way: brute force
# # Compare to every single num in the rest of the array
# # Check for 1st num: O(n)
# # Check for every num in arr: O(n^2)
# # N = size of the input array
# # Time complexity: O(n^2)
# # Space: O(1) (not req any extra memory)
# class Solution:
#     def hasDuplicate(self, nums: List[int]) -> bool:
#         for i in range(len(nums)):
#             for j in range(i+1, len(nums)):
#                 if nums[i] == nums[j]:
#                     return True
#         return False
#
# # Better
# # 2nd: sorting
# # take arr and sort from smallest to largest
# # sort => duplicates be adjacent
# # only need to iterate thru arr once
# # (comparing 2 neighbors in arr, check if they are duplicates)=>shift pointer to next till the end
# # Time: O(nlogn) (due to sorting)
# # Space: O(1) (not req any extra space if not count space used by sorting algo)
# class Solution:
#     def hasDuplicate(self, nums: List[int]) -> bool:
#         nums.sort()
#         for i in range(1, len(nums)):
#             if nums[i] == nums[i-1]:
#                 return True
#         return False

# Sacrifice space =>better time complex
# not sort input/default input, but use extra mem (hash set)
# hash set: allow insert elems in hash set in O(1) time
# allow to check
# can ask does certain val exist in hashmap
# does not exist in hashmap = not a duplicate (not check every other val in arr)
# after check if dup, add to hash set
# each operation is O(1), do that for every val in input arr
# only scan thru list of inputs once =>Time: O(n)
# space: O(n) bec used hash set and mem that hashset wil use can be up to size o input arr (n)
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = set()

        # for every val in input arr
        for n in nums:
            # is n a duplicate? already in hash set?
            if n in hashset:
            #     arr contains duplicates
                return True
            hashset.add(n)
        return False


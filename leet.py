class Solution:
   def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            firstnumber = nums[i]
            for j in range(1, len(nums)):
                secondnumber = nums[j]
                if firstnumber + secondnumber == target:
                    return[i, j]
        return[-1, -1]        
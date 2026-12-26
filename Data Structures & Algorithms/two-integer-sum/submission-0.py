class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hai = {}
        for i in range(len(nums)):
            if(nums[i] in hai):
                return [hai[nums[i]], i]
            hai[target-nums[i]] = i

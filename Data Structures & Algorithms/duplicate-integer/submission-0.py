class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hai = {}
        for i in range(len(nums)):
            if nums[i] not in hai:
                hai[nums[i]] = 1
            else:
                return True
        return False
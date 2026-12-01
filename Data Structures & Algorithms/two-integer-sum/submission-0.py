class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        difference = {}
        for i in range(0, len(nums)):
            if target - nums[i] in difference:
                return [difference[target-nums[i]], i]
            else:
                difference[nums[i]] = i


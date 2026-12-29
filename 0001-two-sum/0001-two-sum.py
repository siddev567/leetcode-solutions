class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, x in enumerate(nums):
            compliment = target - x
            if compliment in seen:
                return [seen[compliment],i] 
            seen[x] = i

        
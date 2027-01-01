class Solution:
    def findMin(self, nums: list[int]) -> int:
        l,r = min(nums) , max(nums)

        res = r

        while l <= r:
            k = (l+r)//2
            if res> k:
                res = k
                r = k - 1
            else: 
                l = k + 1
        return res

        
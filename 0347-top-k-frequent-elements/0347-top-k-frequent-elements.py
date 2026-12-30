class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i,0) + 1
        
        bucket = [[] for i in range(len(nums) + 1)]

        for i,c in freq.items():
            bucket[c].append(i)

        res = []

        for c in range (len(bucket)-1,-1,-1):
            for i in bucket[c]:
                res.append(i)
                if len(res) == k:
                    return res
        return res
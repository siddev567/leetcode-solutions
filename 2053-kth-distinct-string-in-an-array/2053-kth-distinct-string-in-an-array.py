class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for i in arr:
            freq[i] = freq.get(i,0)+1
        
        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""

        
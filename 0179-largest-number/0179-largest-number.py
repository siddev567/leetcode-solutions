class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        strs = [str(x) for x in nums]

        def com(a: str,b: str) -> int:
            if a + b > b + a:
                return -1
            elif a + b < b + a:
                return 1
            return 0

        strs.sort(key=cmp_to_key(com))

        return "0" if strs[0]=="0" else "".join(strs)

        
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count={}
        for i in bulbs:
            count[i]=count.get(i,0)+1
        return sorted([b for b,freq in count.items() if freq %2 == 1])

        
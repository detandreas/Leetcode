class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        kids = numChildren + 1
        bags = 0
        while kids > 0:
            bags += 1
            a_take = min(numAdults, 4)
            k_take = 12 - a_take
            numAdults -= a_take
            kids -= k_take
        return 5 * (bags - 1)

s = Solution()
numAdults = 9
numChildren = 15
print(s.candyDistribution(numAdults, numChildren))


class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        res = []
        for q in queries:

            if q[0] == 1:
                nums[q[1]] = q[2]
                continue

            weight = 1
            sum = 0
            for i in range(q[1], q[2] + 1):
                sum += weight * nums[i]
                weight += 1
            res.append(sum)
        return res

s = Solution()
nums = [2, 3, 3, 6]
queries = [[2, 0, 3], [2, 3, 3], [1, 3, 4], [2, 0, 3], [2, 1, 3]]
print(s.rangeWeightedSum(nums, queries))

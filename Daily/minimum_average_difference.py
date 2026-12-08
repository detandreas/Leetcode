class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total, n = sum(nums),len(nums)
        min_avg_diff, min_idx = float("inf"), -1
        first_sum = 0
        for i in range(len(nums)):
            first_sum += nums[i]

            if n - i - 1 != 0:
                avg_diff = abs(first_sum // (i + 1) - (total - first_sum) // (n - i - 1))
            else:
                avg_diff = first_sum // (i + 1)

            if avg_diff < min_avg_diff:
                min_avg_diff = avg_diff
                min_idx = i

        return min_idx


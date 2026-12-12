class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort(key=lambda x: abs(x), reverse=True)
        prod = nums[0] * nums[1]
        if prod < 0:
            prod *= -10**5
        else:
            prod *= 10**5
        return prod


s = Solution()
nums = [-4,-2,-1,-3]
print(s.maxProduct(nums))
        

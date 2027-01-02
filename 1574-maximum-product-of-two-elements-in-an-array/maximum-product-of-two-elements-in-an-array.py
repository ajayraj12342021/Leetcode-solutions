class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort()
        ans= (nums[-1]-1)*(nums[-2]-1)

        return ans
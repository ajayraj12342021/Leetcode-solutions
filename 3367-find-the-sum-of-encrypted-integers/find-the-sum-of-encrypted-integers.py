class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        ans=0
        for n in nums:
            s=str(n)
            ans+= int(max(s)*len(s))
        return ans 
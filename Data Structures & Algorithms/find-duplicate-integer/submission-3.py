class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        s=nums[0]
        f=nums[nums[0]]
        while s!=f:
            s=nums[s]
            f=nums[nums[f]]
        x=0
        while x!=s:
            x=nums[x]
            s=nums[s]
        return s
        
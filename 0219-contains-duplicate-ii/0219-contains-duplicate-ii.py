class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        x={}
        for i in range(0,len(nums)):
            if abs(i-x.get(nums[i],float('inf')))<=k:
                return True
            x[nums[i]]=i
        return False
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        
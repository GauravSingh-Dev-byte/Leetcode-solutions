class Solution(object):
    def findMaxAverage(self, nums, k):
        s=0
        m=0
        cw=0
        if k==1:
            return max(nums)
        for x in nums[:k]:
            cw+=x
        m=cw
        for x in nums[k:]:
            cw=(cw-nums[s]+x)
            if cw>m:
                m=cw
            s+=1

        return float(m)/k
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        
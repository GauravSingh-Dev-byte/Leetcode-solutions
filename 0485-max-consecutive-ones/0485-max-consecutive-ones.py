class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        m=0
        c=0
        for x in nums:
            if x==0:
                m=max(m,c)
                c=0
            else:
                c+=1
        m=max(m,c)
        return m
        """
        :type nums: List[int]
        :rtype: int
        """
        
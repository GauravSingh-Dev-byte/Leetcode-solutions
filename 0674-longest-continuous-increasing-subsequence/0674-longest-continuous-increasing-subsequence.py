class Solution(object):
    def findLengthOfLCIS(self, nums):
        lc=1
        c=1
        l=nums[0]
        for x in nums[1:]:
            if x>l:
                c+=1
                lc=max(c,lc)
            else:
                c=1
            l=x
        return lc




        """
        :type nums: List[int]
        :rtype: int
        """
        
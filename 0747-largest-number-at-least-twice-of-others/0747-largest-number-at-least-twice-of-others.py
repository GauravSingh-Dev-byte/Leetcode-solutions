class Solution(object):
    def dominantIndex(self, nums):
        l=-1
        s=l
        for x in nums:
            if x>l:
                s=l
                l=x
            elif x>s:
                s=x
        if l>=2*s:
            return nums.index(l)
        return -1

        """
        :type nums: List[int]
        :rtype: int
        """
        
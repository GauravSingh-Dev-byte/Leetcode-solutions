class Solution(object):
    def missingNumber(self, nums):
        r=len(nums)
        s=0
        for i in range(r+1):
            s+=i
        a_s=0
        for x in nums:
            a_s+=x
        return s-a_s
        """
        :type nums: List[int]
        :rtype: int
        """
        
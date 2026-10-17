class Solution(object):
    def singleNumber(self, nums):
        x=set(nums)
        a=3*sum(x)
        b=sum(nums)
        return (a-b)/2
        """
        :type nums: List[int]
        :rtype: int
        """
        
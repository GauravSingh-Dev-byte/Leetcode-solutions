class Solution(object):
    def findErrorNums(self, nums):
        s=set(nums)
        fm=0
        for n in range(1,len(nums)+1):
            fm+=n
        fd=0
        for n in s:
            fd+=n
        a=0
        for n in nums:
            a+=n
        return [a-fd,fm-fd]
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
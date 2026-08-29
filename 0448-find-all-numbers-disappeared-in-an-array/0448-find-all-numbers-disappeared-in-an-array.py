class Solution(object):
    def findDisappearedNumbers(self, nums):
        ret=[]
        tc=[0]*(len(nums)+1)
        for x in nums:
            if tc[x]==0:
                tc[x]=1
        for i in range(1,len(tc)):
            if tc[i]==0:
                ret.append(i)
        return ret
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
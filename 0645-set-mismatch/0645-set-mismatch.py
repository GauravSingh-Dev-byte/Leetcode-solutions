class Solution(object):
    def findErrorNums(self, nums):
        d={}
        a=[]
        for x in nums:
            d[x]=d.get(x,0)+1
        for x in range(1,len(nums)+1):
            if d.get(x,0)==2:
                a.append(x)
        for x in range(1,len(nums)+1):
            if x not in d:
                a.append(x)
        return a
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
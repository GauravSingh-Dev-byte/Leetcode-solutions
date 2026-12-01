class Solution(object):
    def majorityElement(self, nums):
        d={}
        for x in nums:
            d[x]=d.get(x,0)+1
        n=len(nums)//3
        ret=[]
        for x in d:
            if (d[x])>n:
                ret.append(x)
        return ret
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
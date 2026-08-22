class Solution(object):
    def twoSum(self, nums, target):
        d={}
        for i in range (0,len(nums)):
            
            if(d.get(target-nums[i],-1)>-1):
                return [i,d[target-nums[i]]]
            d[nums[i]]=d.get(nums[i],i)


        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        
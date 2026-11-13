class Solution(object):
    def minSubArrayLen(self, target, nums):
        s=0
        e=0
        c=0
        Sum=0
        mc=len(nums)+1
        while e<len(nums):
            Sum+=nums[e]
            c+=1
            while Sum>=target:
                mc=min(mc,c)
                Sum-=nums[s]
                s+=1
                c-=1
            e+=1


        if mc==len(nums)+1:
            return 0
        return mc

            

        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        
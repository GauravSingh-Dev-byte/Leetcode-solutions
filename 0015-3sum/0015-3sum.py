class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        ret=[]
        for i in range(0,len(nums)-1):
            if i>0 and nums[i]==nums[i-1]:
                continue
            lp = i+1
            rp = len(nums)-1
            while(lp<rp):
                s=nums[lp]+nums[i]+nums[rp]
                if s>0:
                    rp-=1
                elif s<0:
                    lp+=1
                else:
                
                    ret.append([nums[lp],nums[i],nums[rp]])
                    rp-=1
                    lp+=1
                    while lp<rp and nums[lp]==nums[lp-1]:
                        lp+=1
                    
                    
        return ret
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        
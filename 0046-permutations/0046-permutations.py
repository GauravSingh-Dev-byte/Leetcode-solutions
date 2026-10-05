class Solution(object):
    def ans(self,nums,i,ret):
        if i==len(nums):
            ret.append(nums[:])
            return

        for x in range(i,len(nums)):
            nums[x],nums[i]=nums[i],nums[x]
            self.ans(nums,i+1,ret)  
            nums[i],nums[x]=nums[x],nums[i]
        
    def permute(self, nums):
        i=0
        ret=[]
        self.ans(nums,i,ret)
        return ret
        
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        
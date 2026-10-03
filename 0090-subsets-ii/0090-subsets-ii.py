class Solution(object):
    def subs(self, nums, ans, i, ret):
        #For whenever it hits the limit(base case)-
        if i == len(nums):
            ret.append(ans[:])
            return
        
        #including the next element-
        ans.append(nums[i])
        self.subs(nums,ans,i+1,ret)

        #excluding the last element that was included-
        ans.pop()

        #including further elements-
        while i<len(nums)-1 and nums[i]==nums[i+1]:
            i+=1
        self.subs(nums,ans,i+1,ret)
        
    def subsetsWithDup(self, nums):
        nums.sort()
        ans=[]
        ret=[]
        self.subs(nums,ans,0,ret)
        return ret
        
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        
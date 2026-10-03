class Solution(object):
    def subs(self, nums, ans, i, ret):
        if i == len(nums):
            ret.append(ans[:])
            return
        ans.append(nums[i])
        self.subs(nums,ans,i+1,ret)

        ans.pop()
        self.subs(nums,ans,i+1,ret)
    def subsets(self, nums):
        ans=[]
        ret=[]
        self.subs(nums,ans,0,ret)
        return ret
        
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        
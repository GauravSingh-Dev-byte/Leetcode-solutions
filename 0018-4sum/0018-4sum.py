class Solution(object):
    def fourSum(self, nums, target):
        nums.sort()
        ret=[]
        n=len(nums)
        for i in range(n):
            if i>0 and nums[i]==nums[i-1]:
                continue
            for j in  range(i+1,n):
                if j > i+1 and nums[j]==nums[j-1]:
                    continue
                s=j+1
                e=n-1
                while s<e:
                    if nums[i]+nums[j]+nums[s]+nums[e]<target:
                        s+=1
                    elif nums[i]+nums[j]+nums[s]+nums[e]>target:
                        e-=1
                    else:
                        ret.append([nums[i],nums[j],nums[s],nums[e]])
                        s+=1
                        e-=1
                        
                        while s<e and nums[s]==nums[s-1]:
                            s+=1
        return ret

        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        
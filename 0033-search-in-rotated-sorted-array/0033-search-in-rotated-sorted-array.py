class Solution(object):
    def search(self, nums, target):
        s=0
        e=len(nums)-1
        m=(s+e)//2
        while(s<=e and nums[m]!=target):
            if nums[s]<=nums[m]:
                if target<nums[m] and target>=nums[s]:
                    e=m-1
                else:
                    s=m+1
            else:
                if target<=nums[e] and target>nums[m]:
                    s=m+1
                else:
                    e=m-1
            m=(s+e)//2
        if target == nums[m]:
            return m
        else:
            return -1

        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        
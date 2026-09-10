class Solution(object):
    def pivotIndex(self, nums):
        ls=[]
        rs=[]
        m=0
        for x in nums:
            ls.append(m)
            m+=x
            
        m=0
        for x in nums[::-1]:
            rs.append(m)
            m+=x
            
        rs.reverse()
        i=0
        while i<len(ls):
            if ls[i]==rs[i]:
                return i
            i+=1
        return -1

        """
        :type nums: List[int]
        :rtype: int
        """
        
class Solution(object):
    def plusOne(self, digits):
        s=""
        ret=[]
        for x in digits:
            s+=str(x)
        i=int(s)+1
        for x in str(i):
            ret.append(int(x))
        return ret
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        
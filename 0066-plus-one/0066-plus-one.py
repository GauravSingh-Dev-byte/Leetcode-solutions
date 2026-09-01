class Solution(object):
    def plusOne(self, digits):
        c=0
        for i in range(len(digits)-1,-1,-1):
            if digits[i]==9:
                digits[i]=0
            else:
                digits[i]+=1
                return digits
        ret=[1]
        ret.extend(digits)
        return ret
            
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        
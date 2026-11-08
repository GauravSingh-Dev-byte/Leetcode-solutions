class Solution(object):
    def canWinNim(self, n):
        if n%4==0:
            return False        #for every multiple of 4 number of stones no cofiguration of stone picking can result  in you winning
        return True
        """
        :type n: int
        :rtype: bool
        """
        
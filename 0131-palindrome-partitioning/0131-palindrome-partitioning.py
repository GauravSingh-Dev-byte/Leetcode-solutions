class Solution(object):
    #FUNCTION TO CHECK VALID PALLINDROME-
    def isp(self,st):
        for j in range((len(st))//2):
            if st[j]!=st[(len(st)-1)-j]:
                return False
        return True

    #MAIN FUNCTION-
    def ret(self,s,x,y,):
        #BASE CASE-
        if s=="":
            x.append(y[:])
            return
        
        #CREATING PARTITIONS-
        for i in range(len(s)):
            st=s[:i+1]
            
            if self.isp(st):        #PALLINDROME CHECK FOR CURRENT PARTITION
                y.append(st)            #INCLUDING THE VALID PARTITION
                self.ret(s[i+1:],x,y)       #RECURSIVE CALL TO THE SAME FUNCTION
                y.pop()                         #BACKTRACKING    
            
    def partition(self, s):
        x=[]
        y=[]
        self.ret(s,x,y)
        return x


        """
        :type s: str
        :rtype: List[List[str]]
        """
        
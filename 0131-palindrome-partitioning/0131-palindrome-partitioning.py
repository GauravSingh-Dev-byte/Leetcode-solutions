class Solution(object):
    def isp(self,st):
        for j in range((len(st))//2):
            if st[j]!=st[(len(st)-1)-j]:
                return False
        return True
    def ret(self,s,x,y,):
        if s=="":
            x.append(y[:])
            return
        
        for i in range(len(s)):
            st=s[:i+1]
            if self.isp(st):
                y.append(st)
                self.ret(s[i+1:],x,y)
                y.pop()
            
    def partition(self, s):
        x=[]
        y=[]
        self.ret(s,x,y)
        return x


        """
        :type s: str
        :rtype: List[List[str]]
        """
        
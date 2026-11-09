class Solution(object):
    def getHint(self, secret, guess):
        gs=set(guess)
        d1={}
        d2={}
        c=0
        d=0
        for i in range(len(guess)):
            if guess[i]==secret[i]:
                c+=1                    #counting correctly placed correct elements
            else:
                d2[guess[i]]=d2.get(guess[i],0)+1       #storing the frequencies of all other elements
                d1[secret[i]]=d1.get(secret[i],0)+1
        for x in gs:
            d+=min(d1.get(x,0),d2.get(x,0))             #counting incorrectly placed correct elemsnts
        return str(c)+"A"+str(d)+"B"
        """
        :type secret: str
        :type guess: str
        :rtype: str
        """
        
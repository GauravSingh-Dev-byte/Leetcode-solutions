class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        small=0
        x=0
        i=1
        while(i<len(strs)):
                if(len(strs[i])<len(strs[small])):
                    small=i
                i+=1
        i=0
        while(i<len(strs[small])):
            j=0
            while(j<len(strs)):
                if(strs[j][i]!=strs[small][i]):
                    return strs[small][:i]
                j+=1
            i+=1
        return strs[small]
        
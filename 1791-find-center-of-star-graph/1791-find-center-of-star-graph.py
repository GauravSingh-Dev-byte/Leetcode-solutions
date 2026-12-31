class Solution(object):
    def findCenter(self, edges):
        a=edges[0][0]
        if a==edges[1][0] or a==edges[1][1]:
            return a
        else:
            return edges[0][1]

        
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        
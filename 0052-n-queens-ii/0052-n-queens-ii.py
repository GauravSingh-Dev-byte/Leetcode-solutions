class Solution(object):
    #Function to check if the current space on the board is safe-
    def issafe(self,board,row,col,n):

        #checking for the current row-
        for i in range(n):
            if board[row][i]=="Q":
                return False

        #checking for the current column-
        for i in range(n):
            if board[i][col]=="Q":
                return False

        #checking for the left diagonal-
        for i in range(1, n):
            r=row-i
            c=col-i
            if r<0 or c<0:
                break
            if board[r][c] == "Q":
                return False

        #checking for the right diagonal-
        for i in range(1, n):
            r=row-i
            c=col+i
            if r<0 or c>=n:
                break
            if board[r][c] == "Q":
                return False
        return True

    def ans(self,board,ret,row,n):
        #base case-
        if row==n:
            ret.append(["".join(row) for row in board])
            return
        
        for i in range(n):
            if self.issafe(board,row,i,n):
                #adding a queesn to the spot-
                board[row][i]="Q"

                #calling for the next row-
                self.ans(board,ret,row+1,n)

                #emptying the spot for backtracking-
                board[row][i]="."

    def totalNQueens(self, n):
        board = [["."] * n for _ in range(n)]
        row=0
        ret=[]
        self.ans(board,ret,row,n)
        
        return len(ret)
        
        """
        :type n: int
        :rtype: int
        """
        
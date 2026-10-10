class Solution {
public:
    bool issafe(vector<vector<char>>& board, int i, int j, int a) {
        char digit = '0' + a;

        for (int k = 0; k < 9; k++) {
            if (board[i][k] == digit)
                return false;

            if (board[k][j] == digit)
                return false;
        }

        int p = (i / 3) * 3;
        int q = (j / 3) * 3;

        for (int x = p; x < p + 3; x++) {
            for (int y = q; y < q + 3; y++) {
                if (board[x][y] == digit)
                    return false;
            }
        }

        return true;
    }

    bool ans(vector<vector<char>>& board, int i, int j) {
        if (i == 9)
            return true;

        int nr = i;
        int nc = j + 1;

        if (nc == 9) {
            nc = 0;
            nr++;
        }

        if (board[i][j] != '.') {
            return ans(board, nr, nc);
        }

        for (int a = 1; a <= 9; a++) {
            if (issafe(board, i, j, a)) {
                board[i][j] = '0' + a;

                if (ans(board, nr, nc))
                    return true;

                board[i][j] = '.';
            }
        }

        return false;
    }

    void solveSudoku(vector<vector<char>>& board) {
        ans(board, 0, 0);
    }
};
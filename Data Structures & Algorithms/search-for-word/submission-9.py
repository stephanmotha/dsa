class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def dfs(row, col, seen, word):
            if len(word) == 0:
                return True
            if row >= len(board) or col >= len(board[0]) or row < 0 or col < 0 or (row, col) in seen or board[row][col] != word[0]:
                return False

            seen.add((row, col))
            # print(board[row][col])
            # print(seen)
            down = dfs(row + 1, col, seen, word[1:])
            right = dfs(row, col+ 1, seen, word[1:])
            up = dfs(row - 1, col, seen, word[1:])
            left = dfs(row , col - 1, seen, word[1:])
            seen.remove((row, col))
            return down or right or left or up
            
                
            
            return False
            
            


        for row in range(len(board)):
            for col in range(len(board[row])):
                if board[row][col] == word[0]:
                    if dfs(row, col, set(), word):
                        return True

        return False
        
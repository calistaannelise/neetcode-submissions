class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        for x in range(len(board)):
            for y in range(len(board[0])):
                if self.search(board, word, 0, x, y, [[False]*len(board[0]) for _ in range(len(board))]):
                    return True;
        return False
    
    def search(self, board, word, w_idx, x, y, visited) -> bool:
        if w_idx >= len(word):
            return True
        if x < 0 or x >= len(board) or y < 0 or y >= len(board[0]) or board[x][y] != word[w_idx] or visited[x][y]:
            return False
        w_idx += 1
        visited[x][y] = True

        found = self.search(board, word, w_idx, x + 1, y, visited) or self.search(board, word, w_idx, x - 1, y, visited) or self.search(board, word, w_idx, x, y + 1, visited) or self.search(board, word, w_idx, x, y - 1, visited)
        if not found:
            visited[x][y] = False
        return found

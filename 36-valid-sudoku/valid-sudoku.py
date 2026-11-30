class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [[] for _ in range(9)]
        cols = [[] for _ in range(9)]
        boxes = [[] for _ in range(9)]

        for i in range(9):
            for j in range(9):
                current_num = board[i][j]

                if current_num == ".":
                    continue

                if (
                    current_num in rows[i]
                    or current_num in cols[j]
                    or current_num in boxes[(i // 3) * 3 + j // 3]
                ):
                    return False

                rows[i].append(current_num)
                cols[j].append(current_num)
                boxes[(i // 3) * 3 + j // 3].append(current_num)
        
        return True

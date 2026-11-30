class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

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

                rows[i].add(current_num)
                cols[j].add(current_num)
                boxes[(i // 3) * 3 + j // 3].add(current_num)
        
        return True

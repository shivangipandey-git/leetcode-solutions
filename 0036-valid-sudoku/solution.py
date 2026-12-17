from typing import List

class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        for i in range (9):
            seen = []
            for j in range (9):
                value = board[i][j]
                if value == ".":
                    continue
                elif value not in seen:
                    seen.append(value)
                else:
                    return False

            for j in range (9):
                check = []
                for i in range (9):
                    value = board[i][j]
                    if value == ".":
                        continue
                    elif value not in check:
                        check.append(value)
                    else:
                        return False

            boxes = {}

            for i in range (9):
                for j in range (9):
                    value = board [i][j]
                    if value == ".":
                        continue
                    key = (i//3, j//3)
                    if key not in boxes:
                        boxes[key] = []
                    elif value in boxes[key]:
                        return False
                    else:
                        value.append(boxes[key])
            return True
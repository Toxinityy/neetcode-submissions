class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seenBox = [set() for _ in range(9)]

        for i in range(9):
            seenRow = set()
            seenCol = set()

            for j in range(9):
                valRow = board[i][j]
                valCol = board[j][i]

                boxIndex = (i // 3) * 3 + (j // 3)
                
                if valRow != ".":
                    if valRow in seenRow:
                        return False
                    seenRow.add(valRow)

                if valCol != ".":
                    if valCol in seenCol:
                        return False
                    seenCol.add(valCol)
                
                if valRow != ".":
                    if valRow in seenBox[boxIndex]:
                        return False
                    seenBox[boxIndex].add(valRow)
        return True
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for i in board:
            if self.row_checker(i) == False:
                return False

        for x in range(0, len(board), 3):
            for y in range(0, len(board[x]), 3):
                cube = []

                for s in range(x, x+3):  # FIX 1
                    cube.append(board[s][y:y+3])

                if self.cube_checker(cube) == False:  # FIX 2
                    return False

        for t in range(len(board)):
            c = []

            for p in range(len(board[t])):
                c.append([board[p][t]])

            if self.column_checker(c) == False:
                return False

        return True

    def cube_checker(self, cube):
        hashmap = {}

        for i in cube:  # FIX 3
            for j in i:
                if j != "." and j not in hashmap:  # FIX 4
                    hashmap[j] = 1
                elif j != "." and j in hashmap:
                    return False

        return True

    def row_checker(self, row):
        hashmap = {}

        for i in range(len(row)):
            if row[i] != "." and row[i] not in hashmap:  # FIX 5
                hashmap[row[i]] = 1
            elif row[i] != "." and row[i] in hashmap:
                return False

        return True

    def column_checker(self, col):
        hashmap = {}

        for i in col:  # FIX 6
            for j in i:
                if j != "." and j not in hashmap:  # FIX 7
                    hashmap[j] = 1
                elif j != "." and j in hashmap:
                    return False

        return True
class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        count=0
        for i in range(len(grid)):
            row=grid[i]
            for start in range(len(grid)):
                column=[]
                for j in range(len(grid)):
                    column.append(grid[j][start])
                if row==column:
                    count+=1
        return count
                
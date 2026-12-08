class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # nums sorted, descending
        # return index (1-indexed) [x, y] sum up to target, x<y and x!=y
        x = 0
        y=len(numbers)-1

        print(numbers[x], numbers[y])
        while x<y:
            if numbers[x]+numbers[y] == target:
                return [x+1, y+1]
            elif numbers[x]+numbers[y]-target >0:
                y -=1
            elif numbers[x]+numbers[y]-target < 0:
                x+=1
        
        # while x!=len(numbers)-1 and y!=len(numbers):
        #     for i in range(y, len(numbers)):
        #         print(numbers[i])
        #     x+=1
        #     y+=1
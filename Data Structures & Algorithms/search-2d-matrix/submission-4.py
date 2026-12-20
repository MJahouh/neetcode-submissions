class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l = 0
        r= len(matrix)-1
        arr = []
        while l<=r:
            m = (r+l)//2

            if matrix[m][0]>target:
                r=m-1
            elif matrix[m][-1]<target:
                l = m+1
            else:
                arr = matrix[m]
                break
        l=0
        r=len(arr)-1
        while l<=r:
            m= (l+r)//2
            
            if arr[m]==target:
                return True
            elif arr[m]<target:
                l=m+1
            elif arr[m]>target:
                r=m-1
        return False
            

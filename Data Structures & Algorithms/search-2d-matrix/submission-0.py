class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows=len(matrix)
        cols=len(matrix[0])
        left=0
        right=rows*cols
        while left<right:
            mid=left+(right-left)//2
            if matrix[mid//cols][mid%cols]<target:
                left=mid+1
            elif matrix[mid//cols][mid%cols]>target:
                right=mid
            else:
                return True
        return False
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        arr=sorted(nums)
        myFinal=[]
        for i in range(len(arr)):
            first=arr[i]
            left=i+1
            if i>0 and arr[i] == arr[i-1]:
                continue
            right=len(arr)-1
            while left<right:
                if arr[left]+arr[right]<0-first:
                    left+=1
                elif arr[left]+arr[right]>0-first:
                    right-=1
                else:
                    myFinal.append([arr[i],arr[left],arr[right]])
                    left+=1
                    right-=1
                    while left<right and arr[left]==arr[left-1]:
                        left+=1
                    while left<right and arr[right]==arr[right+1]:
                        right-=1
        return myFinal


class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        ans = []

        for i in range(len(arr)):

            if i == len(arr)-1:
                ans.append(-1)

            else:
                greatest= max(arr[i+1:])
                ans.append(greatest)

        return ans                   


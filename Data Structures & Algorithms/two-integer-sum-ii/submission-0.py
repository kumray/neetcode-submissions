class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i =0 ; j=len(numbers)-1
        for f in range(len(numbers)-1):
            if numbers[i] +numbers[j]>target :
                j-=1
            elif numbers[i] +numbers[j]<target :
                i+=1
            else :
                break
        return [i+1,j+1]

        
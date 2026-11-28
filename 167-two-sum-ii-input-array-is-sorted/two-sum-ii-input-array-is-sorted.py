class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        if len(numbers) < 1: return -1
        i = 0
        j = len(numbers) - 1

        while i<j:
            if numbers[i] + numbers[j] == target:
                return [i+1, j+1]
            elif numbers[i] + numbers[j] > target:
                j -= 1
            elif numbers[i] + numbers[j] < target:
                i += 1
            else:
                return -1
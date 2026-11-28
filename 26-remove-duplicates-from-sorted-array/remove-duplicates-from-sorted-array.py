class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        off = 0
        cm = 1
        while cm < len(nums):
            if nums[cm] != nums[cm-1]:
                nums[off+1] = nums[cm]
                off += 1
            cm += 1
        return off+1



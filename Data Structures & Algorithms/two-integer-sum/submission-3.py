class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        differences = {}
        for i in range(len(nums)):
            difference = target - nums[i]
            differences[difference] = i
        for j in range(len(nums)):
            if nums[j] in differences.keys() and differences[nums[j]] != j:
                return sorted([differences[nums[j]], j])


# nums[i] = target - nums[j]; i != j

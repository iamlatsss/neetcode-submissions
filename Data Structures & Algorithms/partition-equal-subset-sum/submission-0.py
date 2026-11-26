class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False

        target = total // 2

        possible_sums = {0}

        for num in nums:
            new_sum = set()

            for s in possible_sums:
                new_sum.add(s + num)

            possible_sums = possible_sums | new_sum

            if target in possible_sums:
                return True

        return False

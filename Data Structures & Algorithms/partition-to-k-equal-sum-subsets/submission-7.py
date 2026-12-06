class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        # Start building subsets one by one,
        # find combination elements for each subset where sum == target
        # If combination is found, build next subset

        # Sort the input to reduce unnecessary backtracking calls
        nums.sort(reverse=True)
        
        target = sum(nums) // k
        if sum(nums) % k != 0 or max(nums) > target:
            return False

        pick = [False] * len(nums)
        memo = {}   # Different paths can lead to same state, which is already explored, so we memorise those combinations/states
        def helper(i: int, currSum: int, k: int):
            # i: Current element, for backtracking
            # currSum: sum of elements in current subset
            # k: number of subsets created

            if k == 0:
                return True
            if currSum == target:
                return helper(0, 0, k - 1)
            state = (tuple(pick), currSum)
            if state in memo:
                return memo[state]

            # Choose an element from input arr
            for j in range(i, len(nums)):
                if pick[j] or nums[j] + currSum > target:
                    continue
                pick[j] = True
                if helper(i + 1, currSum + nums[j], k):
                    memo[state] = True
                    return True
                pick[j] = False

            memo[state] = False
            return False
        
        return helper(0, 0, k)
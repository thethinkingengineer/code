from typing import List


class Solution:
    # Fixed size sliding window. O(n) time, O(1) space.
    # Multiply the number coming in, divide by the number going out.
    # Assumes no zeros in nums (division breaks on 0); with zeros, recompute that window.
    def maxSubarrayProduct(self, nums: List[int], k: int) -> int:
        window = 1
        for x in nums[:k]:
            window *= x
        best = window
        for i in range(k, len(nums)):
            window = window * nums[i] // nums[i - k]
            best = max(best, window)
        return best


if __name__ == "__main__":
    assert Solution().maxSubarrayProduct([2, 3, 1, 4, 2, 5], 3) == 40
    print("ok")

from typing import List


class Solution:
    # Approach 1: brute force. Compare every pair.
    # Time O(n^2), Space O(1)
    def containsDuplicateBrute(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False

    # Approach 2: sort, then equal values sit next to each other.
    # Time O(n log n), Space O(1) extra if sorting in place (we copy, so O(n))
    def containsDuplicateSort(self, nums: List[int]) -> bool:
        s = sorted(nums)
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                return True
        return False

    # Approach 3: HashSet. A set drops duplicates, so a size mismatch means one existed.
    # Time O(n), Space O(n)
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(set(nums)) != len(nums)


if __name__ == "__main__":
    s = Solution()
    for f in (s.containsDuplicateBrute, s.containsDuplicateSort, s.containsDuplicate):
        assert f([1, 2, 3, 1]) is True
        assert f([1, 2, 3, 4]) is False
        assert f([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    print("all approaches OK")

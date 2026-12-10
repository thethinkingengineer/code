from typing import List


class Solution:
    # Approach 1: HashMap. O(n) time, O(n) space.
    def singleNumberHashMap(self, nums: List[int]) -> int:
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1
        for n in count:
            if count[n] == 1:
                return n

    # Approach 2: XOR. n ^ n = 0 and n ^ 0 = n, so pairs cancel. O(n) time, O(1) space.
    def singleNumber(self, nums: List[int]) -> int:
        res = 0
        for n in nums:
            res ^= n
        return res


if __name__ == "__main__":
    s = Solution()
    for a in ([2, 2, 1], [4, 1, 2, 1, 2], [1]):
        assert s.singleNumber(a) == s.singleNumberHashMap(a)
    print(s.singleNumber([4, 1, 2, 1, 2]))  # 4

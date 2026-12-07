class Solution:
    # Approach 1: convert to a string and compare with its reverse.
    # Time O(log n) (number of digits), Space O(log n)
    def isPalindromeStringReverse(self, x: int) -> bool:
        s = str(x)
        return s == s[::-1]

    # Approach 2: reverse the number with math (no string).
    # Take the last digit with % 10, append it to rev, drop it from x with // 10.
    # Time O(log n), Space O(1)
    def isPalindromeModulo(self, x: int) -> bool:
        if x < 0:
            return False
        original = x
        rev = 0
        while x > 0:
            digit = x % 10
            rev = rev * 10 + digit
            x = x // 10
        return original == rev

    # Approach 3: two pointers on the string (the one in the video).
    # Compare first and last, move both inward, stop at the first mismatch.
    # Time O(log n), Space O(log n) for the string
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        l,r = 0,len(s)-1
        while l<=r:
            if s[l]!=s[r]:
                return False
            l+=1
            r-=1
        return True


if __name__ == "__main__":
    s = Solution()
    for f in (s.isPalindromeStringReverse, s.isPalindromeModulo, s.isPalindrome):
        assert f(121) is True
        assert f(123) is False
        assert f(0) is True
        assert f(10) is False
    assert Solution().isPalindromeStringReverse(-121) is False and Solution().isPalindrome(-121) is False
    print("ok")

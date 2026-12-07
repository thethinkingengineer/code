# 9. Palindrome Number

Problem: https://leetcode.com/problems/palindrome-number/

Return `true` if the integer `x` reads the same forwards and backwards.

| Approach | Time | Space |
|----------|------|-------|
| String reverse (`s == s[::-1]`) | O(log n) | O(log n) |
| Reverse the number with `% 10` and `// 10` (no string) | O(log n) | O(1) |
| Two pointers on the string (the one in the video) | O(log n) | O(log n) |

Code: [palindrome_number.py](palindrome_number.py)

Shorts:
- String reverse: https://youtube.com/shorts/2WP4EmKg5kE
- Modulo trick: https://youtube.com/shorts/F7uwpCxLyf8
- Two pointers: https://youtube.com/shorts/-jKsf9mXItk

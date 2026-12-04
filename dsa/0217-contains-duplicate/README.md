# 217. Contains Duplicate

Problem: https://leetcode.com/problems/contains-duplicate/

Return `true` if any value appears at least twice in `nums`.

| Approach | Time | Space |
|----------|------|-------|
| Brute force (all pairs) | O(n²) | O(1) |
| Sort, check neighbours | O(n log n) | O(1) in place |
| HashSet, loop with early exit | O(n) | O(n) |
| Bonus: `len(set(nums))` one-liner | O(n) | O(n) |

Code: [contains_duplicate.py](contains_duplicate.py)

Video: https://youtu.be/FuXbZAxAbAY

Short: https://youtube.com/shorts/CEcyo2Q4fXw

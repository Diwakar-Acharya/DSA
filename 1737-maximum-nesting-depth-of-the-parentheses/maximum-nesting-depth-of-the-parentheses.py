class Solution:
    def maxDepth(self, s: str) -> int:
        para = {'(': 1, ')': -1}

        depth = 0
        maxi = 0

        for i in range(len(s)):
            depth += para.get(s[i], 0)
            maxi = max(maxi, depth)

        return maxi

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # return len(s.split()[-1])

        R = s.split()
        R.reverse()
        return len(R[0])

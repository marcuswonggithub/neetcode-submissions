class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        def to_count(s):
            arr = [0] * 26
            for ch in s:
                arr[ord(ch) - ord('a')] += 1
            return arr

        s1Count = to_count(s1)
        window = to_count(s2[:len(s1)])

        if window == s1Count:
            return True

        l = 0
        for r in range(len(s1), len(s2)):
            # add right character
            window[ord(s2[r]) - ord('a')] += 1

            # remove left character
            window[ord(s2[l]) - ord('a')] -= 1
            l += 1

            if window == s1Count:
                return True

        return False
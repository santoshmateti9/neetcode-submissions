class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs = sorted(strs)

        left = strs[0]
        right = strs[-1]

        st = ""

        for i in range(min(len(left), len(right))):
            if left[i] == right[i]:
                st += left[i]
            else:
                break
        return st
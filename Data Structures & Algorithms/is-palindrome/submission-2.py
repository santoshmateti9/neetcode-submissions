class Solution:
    def isPalindrome(self, s: str) -> bool:
        str1=s
        str2 = "".join(reversed(str1))
        str1 = "".join([char for char in str1 if char.isalnum()])
        str2 = "".join([char for char in str2 if char.isalnum()])
        str1 = str1.lower()
        str2 = str2.lower()
        left = 0
        while left < len(str1):
            if str1[left] == str2[left]:
                left = left + 1
            else:
                break
        if left == len(str1):
            return True
        else:
            return False
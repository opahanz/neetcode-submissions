class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        new_str =  ""
        for ch in range(0, len(s), 1):
            if s[ch].isalnum():
                new_str += s[ch]
                print("updated:", new_str)
        for ch in range(0, len(new_str) - 1, 1):
                if new_str[ch] == new_str[len(new_str) - 1 - ch]:
                    continue
                return False
        return True
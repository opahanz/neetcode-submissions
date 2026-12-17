class Solution:
    def encode(self, strs: List[str]) -> str:
        final_str = ""
        for word in strs:
            final_str += str(len(word)) + "#" + word
        return final_str

    def decode(self, s: str) -> List[str]:
        fin_list = []
        i = 0
        while i < len(s):
           index = s.find("#")
           word_length = int(s[0:index])
           word = s[(index + 1): (index + 1) + word_length]
           fin_list.append(word)
           s = s.replace(s[0: index + 1 + word_length], "", 1)
        return fin_list


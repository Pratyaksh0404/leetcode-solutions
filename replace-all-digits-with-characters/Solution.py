class Solution:
    def replaceDigits(self, s: str) -> str:
        ans  = []

        for i in range(0, len(s) - 1, 2):
            asc = ord(s[i])
            num = int(s[i + 1])
            ans.append(s[i])
            ans.append(chr(asc + num))
        if len(s) % 2 != 0:
            ans.append(s[-1])

        return ''.join(ans)
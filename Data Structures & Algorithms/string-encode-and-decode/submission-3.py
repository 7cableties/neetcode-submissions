class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []
        for w in strs:
            parts.append(str(len(w)))
            parts.append("$")
            parts.append(w)
        return "".join(parts)


    def decode(self, s: str) -> List[str]:

        decoded = []
        # current word pointers.
        # i = start
        # j = end
        i = 0
        while i < len(s):
            j = i

            while s[j] != "$":
                j += 1
        
            length = int(s[i:j])

            decoded.append(s[j + 1 : j + 1 + length])

            i = j + 1 + length

        return decoded
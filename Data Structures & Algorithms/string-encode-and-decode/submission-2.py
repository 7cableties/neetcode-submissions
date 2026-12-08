class Solution:

    def encode(self, strs: List[str]) -> str:
        # could encode in a header:
        # number of words, e.g.: 5
        # how long each is 1,2,4,6
        # instead of a delimiter. this should (?) work for any ascii characters, as it doesn't depend on delimiter.
        # will try both approaches
        encoded = ""
        for word in strs:
                encoded += (str(len(word))+ "$" + word)

        print(encoded)
        return encoded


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
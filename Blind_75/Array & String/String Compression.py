class Solution(object):
    def compress(self, chars):

        i = 0
        insert = 0

        while i < len(chars):

            iterate = 1

            while i + 1 < len(chars) and chars[i] == chars[i+1]:
                iterate += 1
                i += 1

            chars[insert] = chars[i]
            insert += 1

            if iterate > 1:
                for digit in str(iterate):
                    chars[insert] = digit
                    insert += 1

            i += 1

        return insert
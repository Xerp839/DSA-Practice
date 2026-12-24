class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """


        i = 0
        soln = []

        while i < len(chars):
            iterate = 1

            while i+1 < len(chars) and chars[i] == chars[i+1]:
                iterate += 1
                i +=1

            if iterate > 1:
                soln.append(chars[i])
                soln.append(str(iterate))

            else:
                soln.append(chars[i])

            i += 1

        return len(soln)
class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """


        i = 0
        r = 0
        soln = ""

        while i < len(chars):
            iterate = 1

            while chars[i] == chars[i+1]:
                iterate += 1
                i +=1
                continue

            if iterate > 1:
                soln.append(chars[i])
                soln.append(iterate)

            else:
                soln.append(chars[i])
            
            

        for i in range(len(chars)):
            iterate = 0
            if chars[i] == chars[i+ 1]:
                iterate += 1 

            elif iterate > 0:
                soln.append(chars[i-1])
                soln.append(iterate)

            else:
                soln.append(chars[i-1])

        list(soln)
        return len(soln)
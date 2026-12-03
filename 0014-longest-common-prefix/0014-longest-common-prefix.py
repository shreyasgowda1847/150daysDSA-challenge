class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        prifix=""
        for i in range(len(strs[0])):
            ch =strs[0][i]
            for word in strs[1:]:
                if i>=len(word) or word[i]!=ch:
                    return prifix
                    exit()
                    
            prifix +=ch
        return prifix
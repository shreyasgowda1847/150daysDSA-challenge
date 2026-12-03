class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s)!=len(t):
            return False
        else:
            f={}
            for ch in s:
                f[ch]=f.get(ch,0)+1
            for ch in t:
                if ch not in f or f[ch]==0:
                    return False
                    break
                f[ch]-=1
            return True
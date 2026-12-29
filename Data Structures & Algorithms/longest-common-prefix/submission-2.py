class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans = ""
        current = ''
        i=0
        while i < len(strs[0]):
            current = strs[0][i]
            for s in strs:
                if i < len(s) and current == s[i]:
                    pass
                else: 
                    return ans
            ans+=(s[i])
            i+=1
        return ans
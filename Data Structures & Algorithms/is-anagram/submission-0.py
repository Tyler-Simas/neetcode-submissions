class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_dict, t_dict = {}, {}
        for i in range(len(s)):
            if s[i] in s_dict.keys():
                s_dict[s[i]] += 1
            else:
                s_dict[s[i]] = 1
            
            if t[i] in t_dict.keys():
                t_dict[t[i]] += 1
            else:
                t_dict[t[i]] = 1
        
        for key in s_dict.keys():
            if key not in t_dict.keys() or t_dict[key] != s_dict[key]:
                return False
        
        return True

        
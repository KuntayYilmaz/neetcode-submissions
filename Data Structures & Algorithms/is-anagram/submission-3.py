class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_map = defaultdict(int)
        if len(s) != len(t):
            return False
        for a in s:
            hash_map[a] += 1
        
        for b in t:
            if hash_map[b] == 0:
                return False
            hash_map[b] -= 1
        
        return True
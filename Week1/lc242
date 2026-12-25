class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freq={}
        for wo in s:
            freq[wo]=freq.get(wo,0)+1
        freq1={}
        for wo in t:
            freq1[wo]=freq1.get(wo,0)+1
        return freq==freq1
        
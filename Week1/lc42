class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        for word in strs:
          key = "".join(sorted(word))        # ← the signature
          groups.setdefault(key, []).append(word)
        return list(groups.values())
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_mapping: dict[str, list] = {}
        for s in strs:
            anagram_key = ''.join(sorted(s))
            anagram_mapping.setdefault(anagram_key, []).append(s)
        return [v for v in anagram_mapping.values()]
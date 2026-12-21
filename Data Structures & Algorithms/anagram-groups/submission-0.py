class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        type AnagramKey = set[tuple(str, int)]
        anagram_mapping: dict[AnagramKey, list] = {}
        for s in strs:
            anagram_key = frozenset((c, s.count(c)) for c in s)
            anagram_mapping.setdefault(anagram_key, []).append(s)
        return [v for v in anagram_mapping.values()]
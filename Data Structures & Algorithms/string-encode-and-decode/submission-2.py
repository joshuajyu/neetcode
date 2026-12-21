class Solution:

    def encode(self, strs: List[str]) -> str:
        return ','.join(str(len(s)) for s in strs) + '#' + ''.join(strs)

    def decode(self, s: str) -> List[str]:
        if not s:
            return [s]
        lens = [int(c) for c in s.split('#')[0].split(',') if c]
        strs = s.split('#', 1)[1]
        cur = 0
        pairs = []
        for l in lens:
            pairs.append((cur, cur := cur + l))
        return [strs[i:j] for i, j in pairs]
class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx, n = 0, len(s)
        cnt = 0
        while idx < len(words) and cnt < n:
            cnt += len(words[idx])
            idx += 1

        if cnt != n:
            return False

        return s == "".join(words[0 : idx])


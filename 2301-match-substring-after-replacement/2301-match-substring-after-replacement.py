class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = set()

        for a, b in mappings:
            allowed.add((a, b))

        for i in range(len(s) - len(sub) + 1):
            valid = True

            for j in range(len(sub)):
                if sub[j] != s[i + j]:
                    if (sub[j], s[i + j]) not in allowed:
                        valid = False
                        break

            if valid:
                return True

        return False  
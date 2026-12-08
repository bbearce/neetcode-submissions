class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        def counts(some_string: str):
            stored_counts = {}
            for l in some_string:
                try:
                    if stored_counts[l]:
                        stored_counts[l] +=1
                except:
                    stored_counts[l] = 1
            return stored_counts

        counts_s = counts(s)
        counts_t = counts(t)
        return counts_s == counts_t
from collections import Counter
def minDeletion(s, k):
    words = sorted(Counter(s).values())
    n = len(words)
    return sum(words[:n-k]) if n > k else 0

print(minDeletion("uxyhf",7))
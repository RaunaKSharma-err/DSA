def kthDistinct(arr,k):
    hashmap = {}
    for ch in arr:
        hashmap[ch] = hashmap.get(ch, 0) + 1
    distinctArr = [ch for ch in arr if hashmap[ch] == 1]
    if len(distinctArr) < k:
        return None
    return distinctArr[k - 1]

print(kthDistinct(["d","b","c","b","c","a"],2))
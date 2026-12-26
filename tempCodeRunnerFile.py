def toggleLightBulbs(bulbs):
    hashmap = {}
    for i in range(len(bulbs)):
        hashmap[bulbs[i]] = hashmap.get(bulbs[i],0)+1
    res = []
    for i in hashmap:
        if hashmap[i] % 2 != 0:
            res.append(i)
    return res

print(toggleLightBulbs([10,10]))
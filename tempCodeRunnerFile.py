def replaceDigits(s):
    res=""
    for ch in range(len(s)):
        if ch%2!=0:
            res+=chr(ord(s[ch-1])+int(s[ch]))
            continue
        res+=s[ch]
    return res

print(replaceDigits("a1b2c3d4e"))
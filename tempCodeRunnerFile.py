def isPrefixString(s, words):
    word = ""
    for w in words:
        word += w
        if word == s:
            return True
        if len(word) >= len(s):
            return False
    return False

print(isPrefixString("iloveleetcode",["i","love","leetcode","apples"]))
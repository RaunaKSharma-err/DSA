def secondHighest(s):
    maxi = -1
    second = -1

    for ch in s:
        if ch.isdigit():
            num = int(ch)
            if num > maxi:
                second = maxi
                maxi = num
            elif maxi > num > second:
                second = num
    return second

print(secondHighest("987654"))
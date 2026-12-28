def minLights(lights):
    mini=0
    count=0
    i=0
    while i < len(lights):
        if lights[i] == 0:
            count+=1
            if count == 3:
                lights[i-1]=1
                mini+=1
                count=0
        elif lights[i] > 0:
            count=-lights[i]
        i+=1
    return mini if count == 0 else mini+1

print(minLights([0,0,0,2,0,3,0,0]))
n = int(input())
dct = {}

for _ in range(n):
    words = input().split()
    dct.update({words[0]: words[1]})

finw = input()
if finw in dct.keys():
    print(dct[finw])
elif finw in dct.values():

    for key, value in dct.items():
        if value == finw:
            print(key)

elif finw not in dct.items():
    print(finw)
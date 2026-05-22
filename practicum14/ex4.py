n = int(input())
dct = {}

for _ in range(n):
    words = input().split()
    dct.update({words[0]: words[1:]})

word = input()

for key, value in dct.items():

    for w in value:
        if w == word:
            print(key)

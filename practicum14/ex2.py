n = int(input())
dct = {}

for _ in range(n):
    words = input().split()
    dct.update({words[0]: words[1]})
sent = input().strip('.,?!:;').split()

s = ''

for word in sent:
    if word in dct:
        s = s + ' ' + dct[word]
    else:
        s = s + ' ' + word

print(s.strip())

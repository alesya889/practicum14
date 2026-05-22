line = input()
lst = line.strip(',.?!:').split()
words = set(lst)
pen = sorted([lst.count(x) for x in words], reverse = True)
print(pen)
print(words)

for ind in pen:

    for w in words:
        if lst.count(w) == ind:
            print(w)
            words.remove(w)
            break
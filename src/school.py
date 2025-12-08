text = input()
text = text[:text.index('.')].upper()
max_let = []
max_count = 0
for i in set(list(text)):
    if i == ' ':
        pass
    else:
        if text.count(i) > max_count:
            max_count = text.count(i)
            max_let = [i]
        elif text.count(i) == max_count:
            max_let.append(i)
max_let.sort()
print(max_let[0], max_count)
from collections import Counter


with open("./01.in") as file:
    data = [line.strip() for line in file]
t1 = 1
t2 = 1

n = Counter()

for line in data:
    if line in n:
        n[line] += 1
    else:
        n[line] = 1

c1 = n.most_common(3)
for k, v in c1:
    t1 = t1 * int(k)
print(t1)

c2 = n.most_common()
for k, v in c2[:-4:-1]:
    t2 = t2 * int(k)
print(t2)

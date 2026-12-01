index = 0
truth = []
answer = {}

with open("input.txt") as file:
    for x in file:
        x = x.strip() # Clean the lines
        truth.insert(index, x)
        index += 1

for x in truth:
    answer.update({int(x) : truth.count(x)})

sorted = {k: v for k, v in sorted(answer.items(), key=lambda item: item[1], reverse=True)}

# Extract the 3 last items
a = sorted.popitem()
b = sorted.popitem()
c = sorted.popitem()

print(a[0] * b[0] * c[0])
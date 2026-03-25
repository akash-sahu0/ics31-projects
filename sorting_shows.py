filename = input()

with open(filename, 'r') as f:
    lines = f.readlines()

shows = {}

for i in range(0, len(lines), 2):
    seasons = int(lines[i].strip())
    title = lines[i + 1].strip()

    if seasons not in shows:
        shows[seasons] = []

    shows[seasons].append(title)

with open('output_keys.txt', 'w') as f:
    for key in sorted(shows.keys(), reverse=True):
        f.write(str(key) + ": " + "; ".join(shows[key]) + "\n")

titles = []
for lst in shows.values():
    titles.extend(lst)

titles.sort(reverse=True)

with open('output_titles.txt', 'w') as f:
    for t in titles:
        f.write(t + "\n")
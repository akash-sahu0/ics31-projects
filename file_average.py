filename = input()

total_sum = 0
count = 0

with open(filename, 'r') as infile:
    for line in infile:
        print(line, end='')
        numbers = line.split()
        for num in numbers:
            total_sum += int(num)
            count += 1

if count > 0:
    average = total_sum // count
else:
    average = 0

with open('result.txt', 'w') as outfile:
    outfile.write(str(average))
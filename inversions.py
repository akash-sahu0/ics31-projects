def inversions(seq):

    count = 0

    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                count += 1

    print(count)

if __name__ == '__main__':
    seq = input()
    inversions(seq)
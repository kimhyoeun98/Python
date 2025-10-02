def twoword(s):
    s = s.strip()

    pos1 = s.find(' ')
    pos2 = s.find('\t')
    pos3 = s.find('\n')

    p1 = max(pos1, pos2, pos3)+1

    s2 = s[p1:]

    pos1 = s2.find(' ')
    pos2 = s2.find('\t')
    pos3 = s2.find('\n')

    p2 = max(pos1, pos2, pos3)

    if p2 == -1:
        p2 = len(s)
    else:
        p2 += p1
    return s[p1:p2]

print(twoword("what a beautiful day"))
print(twoword("beautiful day"))

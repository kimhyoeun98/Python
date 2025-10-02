def n4():
    n = input()
    if n.endswith('.png'):
        print(n[:n.rfind('.')] + '.jpg')
    else:
        print(n)

n4()
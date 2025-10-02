def CompareScore(score1, score2, score3, order = True):
    if order:
        if score1 >= score2 and score1 >= score3:
            if score2 >= score3:
                print(score1, score2, score3)
            else:
                print(score1, score3, score2)
        elif score2 >= score1 and score2 >= score3:
            if score1 >= score3:
                print(score2, score1, score3)
            else:
                print(score2, score3, score1)
        else:
            if score1 >= score2:
                print(score3, score1, score2)
            else:
                print(score3, score2, score1)
    else:
        if score1 < score2 and score1 < score3:
            if score2 < score3:
                if score2 < score3:
                    print(score1, score2, score3)
                else:
                    print(score1, score3, score2)
        elif score2 < score1 and score2 < score3:
            if score1 < score3:
                print(score2, score1, score3)
            else:
                print(score2, score3, score1)
        else:
            if score1 < score2:
                print(score3, score1, score2)
            else:
                print(score3, score2, score1)

print("내림차순")
CompareScore(85, 80, 90)
print("오름차순")
CompareScore(85, 80, 90, False)
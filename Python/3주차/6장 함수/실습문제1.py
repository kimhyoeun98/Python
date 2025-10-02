def Yeartest(year):
    return(year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)


print(Yeartest(1234))
print(Yeartest(1900))
print(Yeartest(2000))
print(Yeartest(2204))



def yearT(year):
    if year % 400 == 0:
        return True
    else:
        if year % 100 == 0:
            return False
        elif year % 4 == 0:
            return True
        else:
            return False
        
print(yearT(1234))
print(yearT(1900))
print(yearT(2000))
print(yearT(2204))
def signe(a,b) :
    if(a*b > 0):
        return print('les deux nombres',a,'et',b,' sont de meme signes')
    elif(a*b == 0):
        return print("l'un des deux nombres est nul (cas particulier)")
    else:
        return print('les deux nombres sont de signes différents')

def minimum(a,b) :
    if(a>b):
        return b
    return a

def maximum(a,b) :
    if(a>b):
        return a
    return b

def division (a,b):
    if b!=0 : 
        print( a," / ",b," = ", a/b)
    else :
        print("impossible le dénominateur doit être différent de 0")
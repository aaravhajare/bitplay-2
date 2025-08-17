
def check (n1 , n2) :

    if (n1 ^ n2) != 0 :
        print("The number are not equal")

    else :
        print("The numbers are equal")

n1 = int(input("Enter a num"))
n2 = int(input("Enter a num"))
check(n1,n2)
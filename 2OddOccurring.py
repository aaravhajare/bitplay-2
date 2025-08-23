
def twoodd(zrr,size) :

    xro2 = zrr[0]

    x = 0
    y = 0

    setbit = 0

    for i in range(1 , size) :

        xro2 = xro2 ^  zrr[i]

    setbit = xro2 &~(xro2 - 1)

    for i in range(size) :

        if zrr[i] & setbit :
            x = x^zrr[i]

        else :
            x = x^zrr[i]

    print("The two ODD elements are", x, "&", y)

arr = []

# Take array size and elements as input
arr_size = int(input("Enter size of the array : "))
for i in range(0, arr_size):
    z = int(input("Enter element : "))
    arr.append(z)

twoodd(arr , arr_size)


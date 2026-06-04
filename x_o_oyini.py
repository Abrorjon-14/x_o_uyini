f = [1,2,3,4,5,6,7,8,9]

def chiqarish():
    print(f"""
                    {f[0]} | {f[1]} | {f[2]}
                    ----------
                    {f[3]} | {f[4]} | {f[5]}
                    ----------
                    {f[6]} | {f[7]} | {f[8]}

                """)
def shart():
    return (f[0] == f[1] == f[2] or f[3] == f[4] == f[5] or f[6] == f[7] == f[8] or
            f[0] == f[3] == f[6] or f[1] == f[4] == f[7] or f[2] == f[5] == f[8] or
            f[0] == f[4] == f[8] or f[2] == f[4] == f[6])


while True:

    chiqarish()

    x = int(input("X -> "))
    f[x - 1] = "X"
    chiqarish()

    if shart():
        print("X yutdi !")
        break

    o = int(input("O -> "))
    f[o - 1] = "O"
    chiqarish()

    if shart():
        print("O yutdi !")
        break
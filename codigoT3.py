# T3 :v
def impmat(mat):
    for l in mat:
        print(l) 
    print()
#(99 > lab[f][c] > 0) != 7
def valida(lab, f, c):
    if f < 0 or c < 0:
        return False
    if f >= len(lab) or c >= len(lab[0]):
        return False
    if lab[f][c] == 99:
        return False
    if res[f][c] == 7:
        return False
    return True
#(nrg >= 0)
def labbas(lab, res, f, c):
    global nrg
    kom = 0
    if f == len(lab)-1 and c == len(lab[0])-9: #SI SE PONE -8, NRG QUEDA CON 0. NO SE PORQUE QUEDA CON -1 AL FINAL XD
        if valida(lab, f, c):
            res[f][c] = 7
            return True
        else:
            return False
    else:
        if valida(lab, f, c):
            res[f][c] = 7
            nrg = nrg - lab[f][c]
            impmat(res)
            if labbas(lab, res, f, c-1):
                return True
            elif labbas(lab, res, f+1, c):
                return True
            elif labbas(lab, res, f-1, c):
                return True
            elif labbas(lab, res, f, c+1):
                return True
            else:
                res[f][c] = 99
                return False
        else:
            return False

lab = [
    [1,1,1,1,99,1,1,1,0],
    [1,99,99,1,99,1,99,1,99],
    [1,1,99,1,1,1,99,1,99],
    [99,1,99,1,99,99,99,1,99],
    [1,1,99,-1,1,1,1,3,99],
    [-2,99,99,1,99,99,99,1,1],
    [1,99,1,-1,1,1,1,1,99],
    [1,99,99,99,99,2,99,1,99],
    [0,1,3,1,1,1,99,1,1]
]

nrg = 18

res = [[99 for _ in range(9)] for _ in range(9)]

impmat(lab)
print("--------------------------------------------------------------------------------------------------")
if labbas(lab, res, 0, 8):
    impmat(res)
    print("Salimos del laberinto. ")
    print(nrg)
else:
    print("Ayuda, no hay salida :'v")
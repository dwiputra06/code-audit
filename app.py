d = []
u = []

def t(a,b):
    d.append([a,b,"ada"])

def t2(x,y):
    u.append([x,y])

def p(n,j):
    for i in u:
        if i[1]==n:
            for k in d:
                if k[0]==j:
                    if k[2]=="ada":
                        k[2]="pinjam"
                        print("berhasil")
                    else:
                        print("tidak bisa")
                else:
                    print("buku tidak ada")

def tampil():
    print(d)
    print(u)
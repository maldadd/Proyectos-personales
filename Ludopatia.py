print(f"Bienvenidos a la tragaperra de Maldadds\nComienza con 100 luquitas y podrá ganar mucho más si participa\nEso si, tienes que comprar mis muebles si quieres que te liberé")


import random
Saldo = 100

Camilla = 200
Pc_de_cartón = 50
Florero = 150
Lego = 100
Maquina_de_correr = 500
Trofeo_de_campeones = 3000
Peluche_encantado = 400

pc=10
le=15
flo=20
ca= 25
pe= 50
ma=60
tro= 0




Trio_1 = 45
Trio_2 = 60
Trio_3 = 90

i= 1
j= 2
k= 3
l= 4
m= 5
n= 6
p= 7

q1=""
q2=""
q3=""
q4=""
q5=""
q6=""
q7=""


contador_tiradas = 0

contador= 0

def suma(x,y,z):
    global Trio_1, Trio_2, Trio_3, Saldo,i,j,k,l,m,n,p
    Trio_1 += x
    Trio_2 += x
    Trio_3 += x
    Saldo -= y
    if z == 1:
        i =0
    elif z == 2:
        j =0
    elif z == 3:
        k =0
    elif z == 4:
        l =0
    elif z == 5:
        m =0
    elif z == 6:
        n =0
    elif z == 7:
        p =0


def patata(x,y,z):
    
    if z>0 and Saldo-y>=10:
       suma(x,y,z)
       print("----------------------Comprado----------------------")
    elif z ==0:
        print("----------------------Ya compró----------------------")
    else:
        print("----------------------Se va quedar sin saldo para apostar----------------------")





while True:
    if i == 0 and j == 0 and k == 0 and l==0 and m == 0 and n == 0 and p==0:
        print(f"¡Felicidades, ganó el juego!, su cantidad de tiradas fue: {contador_tiradas}") 
        break
    
    if i == 0 and j == 0 and k == 0 and l==0 and m == 0 and n == 0 and contador== 0:
        Trio_1 += 100
        Trio_2 += 100
        Trio_3 += 100
        contador +=1


    print(f"Su saldo es ¡{Saldo}! $\nLas reglas son los siguientes:\nInviertes 10 soles y deben coincidir los 3 números \npor ahora cuenta con 3 números que otorga la siguientes recompenzas\nUn trio de 1 = {Trio_1}$\nUn trio de 2 = {Trio_2}$\nUn trio de 3 = {Trio_3}$")
    data = float(input("Asi que eliga las siguientes opciones:\n1) Invertir 10 $\n2) Comprar \n3) Salir(Pero pierde su progreso :,c )) \nEscoga con sabiduría: "))
    if data ==  1:
        Saldo = Saldo-10
        a =random.randint(1,3)
        b =random.randint(1,3)
        c =random.randint(1,3)
        if Saldo <= 15:
            a = c = b

        if a == b == c == 1:
            Estado= "¡Trío!"
            Saldo = Saldo+Trio_1
            ganancia = (f"Gana {Trio_1} $")
        elif a == b == c == 2:
            Estado= "¡Trío!"
            Saldo = Saldo+Trio_2
            ganancia = (f"Gana {Trio_2} $")
        elif a == b == c == 3:
            Estado= "¡Trío!"
            Saldo = Saldo+Trio_3
            ganancia = (f"Gana {Trio_3} $")
        else:
            Estado =":("
            ganancia = "¡No se rinda!"
        print(fr"""
                              .-------.
                              |{Estado:<7}|
                  ____________|_______|____________
                 |  __    __    ___  _____   __    |  
                 | / _\\  / /   /___\\/__   \\ / |  _\| 
                 | \\ \\  / /   //  //  / /\\ \\  |  10|  
                 | _\\ \\/ /___/ \\_//  / /  \\/| | _[]| 
                 | \\__/\\____/\\___/   \\/     \ | \[]|
                 |lc=___________________________===| __
                 |  /___________________________\  |\  /
                 |===_______===_______===_______===| ||
                 |  |  {a:<3}  | |  {b:<3}  | |  {c:<3}  |  | ||
                 ||*|_______|*|_______|*|_______|*||_//
                 |===_______===_______===_______===|_/                    
                 |lc=___________________________===|
                 |  /___________________________\  |
                 |   |    {ganancia:<14}       |   |
                _|    \_______________________/    |_
               (_____________________________________)
""")
        contador_tiradas += 1
    elif data == 2:
        while True:
            print("\n\n\n--------------------------------------------------")
            print("Bienvenido a la tienda de empeño de Maldadd: ")
            print(f"Su saldo es ¡{Saldo}!")
            print("Seleccione los siguientes objetos: ")
            print("1) Pc de Cartón (+10 en todas las ganancias) precio: "+str(Pc_de_cartón)+q1)
            print("2) Lego (+15 en todas las ganancias) precio: "+str(Lego)+q2)
            print("3) Florero (+20 en todas las ganancias) precio: "+str(Florero)+q3)
            print("4) Camilla (+25 en todas las ganancias) precio: "+str(Camilla)+q4)
            print("5) Peluche encantado (+50 en todas las ganancias) precio: "+str(Peluche_encantado)+q5)
            print("6) Maquina de correr (+60 en todas las ganancias) precio: "+str(Maquina_de_correr)+q6)
            print("7) Trofeo de campeones (sin beneficios) precio: "+str(Trofeo_de_campeones)+q7)
            print("Si compra los 6 primeros, gana una bonificación de +100 en todas las ganancias  ")
            seleccion= int(input("""Seleccione por número el objeto a comprar, o si quiere salir de la tienda presione "0": """))
            
            if seleccion == 1:
                patata(pc,Pc_de_cartón,i)
                if i == 0:
                    q1="___Ya compró___"
            elif seleccion == 2:
                patata(le,Lego,j)
                if j == 0:
                    q2="___Ya compró___"
            elif seleccion == 3:
                patata(flo,Florero,k)
                if k == 0:
                    q3="___Ya compró___"
            elif seleccion == 4:
                patata(ca,Camilla,l)
                if l == 0:
                    q4="___Ya compró___"
            elif seleccion == 5:
                patata(pe,Peluche_encantado,m)
                if m == 0:
                    q5="___Ya compró___"
            elif seleccion == 6:
                patata(ma,Maquina_de_correr,n)
                if n == 0:
                    q6="___Ya compró___"
            elif seleccion == 7:
                patata(tro,Trofeo_de_campeones,p)
                if p == 0:
                    q7="___Ya compró___"
            elif seleccion == 0:
                print("Muchas gracias, vuelva pronto\n\n\n")
                break
            else:
                print("""Dato no reconocido, intentelo denuevo con 1 de los números mencionados: """)
                


    elif data == 3:
        print(f"Siempre hay segundas oportunidades, su saldo final es de {Saldo} $ y las tiradas que realizó fue {contador_tiradas}")
        break

    else:
        print("""Dato no reconocido, intentelo con "1" y "2" """)
        print("\n")
     

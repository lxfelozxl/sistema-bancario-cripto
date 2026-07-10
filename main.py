import time
import os
menuInicial={1:'Admin', 2:'Ingreso de cliente',3:'Apagar Sistema'}
menuAdmin={1:'Ingresar Usuario',2:'Borrar Usuario',3:'Volver a Menu Principal',4:'Lista de usuarios Registrados'}
basededatosUsuarios={}
def IngresoNuevo():
    while True:
        print('-'*70)
        print(f"{'Ingreso de nuevos Usuarios':^50}")
        print('-'*70)
        try:
            userN=input('Ingrese un nickname: ')
            userNS=str(userN)
            pruserN=input('Esta de acuerdo con su nickname (y/n)')
            pruserNS=str(pruserN)
            if pruserNS=='y':
                basededatosUsuarios[userNS]={}
                contrauserN=input('Ingrese una contraseña de numerica: ')
                contrauserNI=int(contrauserN)
                prcontrauserNI=input('Esta de acuerdo con su contraseña (y/n)')
                if prcontrauserNI=='y':
                    basededatosUsuarios[userNS]['clave']=contrauserNI
                    print('-'*70)
                    print(f"{userNS} Ha sido creado con clave {contrauserNI}")
                    print('-'*70)
                    break
                else:
                    print('-'*70)
                    print('Contraseña rechazada')
                    break
            else:
                print('-'*70)
                print('Nickname rechazado')
                break
            break
        except ValueError:
            print('-'*70)
            print('¡ERROR!: Revise la informacion de nuevo')
            print('-'*70)


def BorrarUsuario():
    pass
def PanelAdmin():
    
    while True:
        try:
            print('-*-'*12)
            for a,aa in menuAdmin.items():
                print(f"{a}.- {aa}")
            print('-*-'*12)
            segundoDato=input('Seleccione una opcion: ')
            segundoDatoI=int(segundoDato)
            if segundoDatoI<1 or segundoDatoI>4:
                print('¡ERROR!: Seleccion fuera de rango')
                print('-'*70)
            elif segundoDatoI==1:
                IngresoNuevo()
                time.sleep(2)   # Espera 2 segundos para que el usuario lea "felox Ha sido creado"
                os.system('cls' if os.name == 'nt' else 'clear')
            elif segundoDatoI==2:
                BorrarUsuario()
            elif segundoDatoI==3:
                print('-*-'*12)
                print('Volviendo a Menu Principal')
                print('-*-'*12)
                return
            elif segundoDatoI==4:
                print(basededatosUsuarios)
        except ValueError:
            print('¡ERROR!: Ha ingresado una letra u comando invalido')
            print('-'*70)

def PanelUsuarios():
    pass

def MenuINI():
    
    while True:
        try:
            print('-'*70)
            print(f"{'Sistema Bancario de CriptoMonedas':^70}")
            print('-'*70)
            for i,ii in menuInicial.items():
                print(f"{i}.- {ii}")
            print('-'*70)
            primerDato=input('Digite una opcion: ')
            print('-'*70)
            primerDatoI=int(primerDato)
            if primerDatoI<1 or primerDatoI>3:
                print("¡ERROR!: Selección fuera de rango")
                print('-'*70)
            elif primerDatoI==1:
                PanelAdmin()
            elif primerDatoI==2:
                PanelUsuarios()
            elif primerDatoI==3:
                print('-'*70)
                print('Cerrando Sesion')
                break
        
        except ValueError:
            print('¡ERROR!: Ha ingresado una letra u simbolo invalido')
            print('-'*70)
MenuINI()
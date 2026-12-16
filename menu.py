from modulo.funciones import Utilizable, Clasificador, Ipv6, SubneteoAutomaticoGuiado, subneteo_manual  # importamos las clases desde funciones.

def menu():
    while True:
        try:
            print('''***** BIENVENIDOS AL MENU *****
            1.Subneteo Automático Guiado
            2.Subneteo Manual
            3.Verificar IP Utilizable
            4.Identificar Rango de IP
            5.Simplificador de Direcciones de IPv6
            6.Salir''')

            op = input('Seleccione la opcion que desee: ')

            if op == '1':
                try:
                    subredes_base = int(input('¿Cuántas subredes necesita?: ').strip())
                    hosts_base = int(input('¿Cuántos hosts por subred necesita?: ').strip())
                    colchon = input('¿Desea añadir un colchón a su red? (s/si/n/no): ').strip().lower()
                    porcentaje_colchon = 0  # valor por defecto

                    if colchon in ['s', 'si']:
                        try:
                            porcentaje_colchon = int(input('Ingrese el porcentaje de colchón que desea agregar (10 o 20): '))
                            if porcentaje_colchon not in [10, 20]:
                                print("Porcentaje inválido. Se usará 0 por defecto.")
                                porcentaje_colchon = 0
                        except ValueError:
                            print("Entrada inválida. Se usará 0 por defecto.")
                            porcentaje_colchon = 0
                    elif colchon in ['n', 'no']:
                        porcentaje_colchon = 0
                        print("No se añadirá colchón.")
                    else:
                        porcentaje_colchon = 0
                        print("Respuesta no válida. Se usará 0 por defecto.")

                    subneteo = SubneteoAutomaticoGuiado()
                    subneteo.configurar(subredes_base, hosts_base, porcentaje_colchon)
                    subneteo.obtener_resultados()

                except ValueError:
                    print('Debes ingresar un número válido.')
                except IndexError:
                    print("No hay suficientes subredes disponibles en el rango IP seleccionado.")
                except OverflowError as e:
                    print(e)

            elif op == '2':
                red_principal = input("Ingrese la dirección de red principal (ej. 192.168.10.0/24): ")
                try:
                    cantidad = int(input("Ingrese la cantidad de subredes: "))
                    tamaños = []
                    for x in range(cantidad):
                        tamaño = int(input(f"Ingrese la cantidad de hosts para la subred {x + 1}: "))
                        tamaños.append(tamaño)
                    vlsm = subneteo_manual()
                    vlsm.configurar(red_principal, tamaños)
                    vlsm.mostrar_resultados()
                except ValueError:
                    print("Error. Asegúrese de ingresar números enteros.")

            elif op == '3':
                try:
                    ip1 = input('Ingrese la direccion IP que desea verificar: ').strip()
                    mascara1 = input('Ingrese la mascara de red: ').strip()
                    red_verificar = Utilizable(ip1, mascara1)
                    red_verificar.Verificar()
                except ValueError:
                    print('Debes ingresar una direccion y mascara valida')

            elif op == '4':
                input_ip = input('Ingrese la direccion IP que desea clasificar: ').strip()
                try:
                    ip_clas = Clasificador(input_ip)
                    ip_clas.clasificar()
                except ValueError:
                    print('Debes ingresar una direccion valida')

            elif op == '5':
                ipv6_user = input('Ingrese la dirección IPv6 que desea simplificar: ').strip()
                try:
                    ipv6_use = Ipv6(ipv6_user)
                    ipv6_use.recortar()
                except ValueError:
                    print('Debes ingresar una direccion valida de IPv6')

            elif op == '6':
                print('chaoo')
                break

        except ValueError:
            print('Debes ingresar un número válido')
        except KeyboardInterrupt:
            print('No intentes tirar mi programa')
        except EOFError:
            print('chaoo')
            break

if __name__ == '__main__':
    menu()

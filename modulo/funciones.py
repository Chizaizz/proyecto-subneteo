import ipaddress #modulo para trabajar con direcciones ip
import math

#subneteo automatico guiado opcion 1 del menu
class SubneteoAutomaticoGuiado:
    def __init__(self): #los atributos
        self.subredes = 0
        self.hosts_por_subred = 0
        self.colchon = 0
        self.hosts_necesarios = 0
        self.rango_base = None #- None es un valor inicial por defecto que indica que aún no se ha definido el rango IP base. se asigna el valor correcto según la cantidad de hosts
        self.mascara_base = 0
        self.resultado_subneteo = [] #una lista porque vamos agregar cosas despues
    def configurar(self, subredes, hosts_por_subred, colchon):
        self.subredes = subredes
        self.hosts_por_subred = hosts_por_subred
        self.colchon = colchon
        #ceil redondea hacia arriba. Se multiplica y divide en vez de usar 1 + colchon/100 para evitar errores de punto flotante
        self.hosts_necesarios = math.ceil(hosts_por_subred * (100 + colchon) / 100)
        self.asignar_rango_base()
        self.calcular_mascara_base()
        self.realizar_subneteo()
    def asignar_rango_base(self):
        if self.hosts_necesarios <= 254:
            self.rango_base = ipaddress.IPv4Network('192.168.0.0/16') #clase C
        elif self.hosts_necesarios <= 65534:
            self.rango_base = ipaddress.IPv4Network('172.16.0.0/12') #clase B
        else:
            self.rango_base = ipaddress.IPv4Network('10.0.0.0/8') #clase A
            if self.hosts_necesarios > 16777214:
                raise OverflowError("Número de hosts demasiado grande para subneteo automático guiado")

    def calcular_mascara_base(self):
        bits_necesarios = math.ceil(math.log2(self.hosts_necesarios + 2)) #+2 para id de red y broadcast
        #math.ceil redondea hacia arriba, log2 es logaritmo base 2 obtener los bits necesarios para representar bits en X numero
        self.mascara_base = 32 - bits_necesarios #calcula los bits para el host
    def realizar_subneteo(self):
        if self.rango_base is None: #agregamos esto para hacer una validacion si no se asigno un rango base
            return
        subredes = list(self.rango_base.subnets(new_prefix=self.mascara_base))
        for x in range(self.subredes):
            red = subredes[x]
            host = list(red.hosts())
            self.resultado_subneteo.append({
                'Subred': x + 1,
                'Hosts': self.hosts_por_subred,
                'Red': str(red.network_address),
                'máscara': str(red.netmask),
                'Primera IP': str(host[0]),
                'Última IP': str(host[-1]),
                'Broadcast': str(red.broadcast_address)
            })
    def obtener_resultados(self):
        print('Resultados del Subneteo Automático Guiado: \n')
        print(f"{'Subred':<8}{'Hosts':<8}{'Red':<16}{'máscara':<16}{'Primera IP':<16}{'Última IP':<16}{'Broadcast':<16}")
        for fila in self.resultado_subneteo:
            print(f"{fila['Subred']:<8}{fila['Hosts']:<8}{fila['Red']:<16}{fila['máscara']:<16}{fila['Primera IP']:<16}{fila['Última IP']:<16}{fila['Broadcast']:<16}")


class Utilizable: #clase para verificar si una ip es utilizable, id de red o broadcast opcion 3 del menu
    def __init__(self, ip, mascara):
        #si la IP es inválida, ip_address lanza ValueError y el menú muestra el mensaje
        self.ip = ipaddress.ip_address(ip)
        self.mascara = mascara
    def Verificar(self):
        try:
            red = ipaddress.ip_network(f'{self.ip}/{self.mascara}', strict=False) #ip network es para que acepte id, broadcast, la ip, la mascara y strict=false es para que no de error si la ip no es de red
            if self.ip == red.network_address:
                print(f'La dirección {self.ip} es una ID de red.')
            elif self.ip == red.broadcast_address:
                print(f'La dirección {self.ip} es una direccion de Broadcast.')
            elif self.ip in red: #revisa si la IP está en la red sin recorrer todos los hosts (antes usaba red.hosts() y se colgaba con IPv6)
                print(f'La dirección {self.ip} es una IP utilizable para un host.')
            else:
                print(f'La dirección {self.ip} no es pertenece a ninguna red.')
        except ValueError:
            print('Dirección IP o máscara inválida.')

# Clase para simplificar direcciones IPv6
class Ipv6: #clase para simplificar direcciones ipv6 opcion 5 del menu
    def __init__(self, ipv6):
        self.ipv6 = ipaddress.IPv6Address(ipv6) #solo acepta IPv6; una IPv4 lanza ValueError
    def recortar(self):
        print(f'Direccion simplificada: {self.ipv6.compressed}') #hace que se comprima la direccion ipv6

#clase para clasificar direcciones ip 4 del menu
class Clasificador:
    def __init__(self, ip):
        self.ip = ipaddress.ip_address(ip)

    def clasificar(self):
        if self.ip.is_loopback:
            print(f'La dirección {self.ip} es una IP de Loopback.')

        elif self.ip.is_multicast:
            print(f'La dirección {self.ip} es una IP Multicast.')

        elif self.ip in ipaddress.IPv4Network('169.254.0.0/16'):
            print(f'La dirección {self.ip} es una IP APIPA.')

        elif self.ip in ipaddress.IPv4Network('10.0.0.0/8'):
            print(f'La dirección {self.ip} es una IP Privada de Clase A.')

        elif self.ip in ipaddress.IPv4Network('172.16.0.0/12'):
            print(f'La dirección {self.ip} es una IP Privada de Clase B.')

        elif self.ip in ipaddress.IPv4Network('192.168.0.0/16'):
            print(f'La dirección {self.ip} es una IP Privada de Clase C.')

        elif self.ip.version == 6 and self.ip.is_link_local:
            print(f'La dirección {self.ip} es una IP Link-Local de IPv6.')

        elif self.ip.version == 6 and self.ip in ipaddress.IPv6Network('fc00::/7'):
            print(f'La dirección {self.ip} es una IP Privada (ULA) de IPv6.')

        elif self.ip in ipaddress.IPv4Network('100.64.0.0/10'):
            print(f'La dirección {self.ip} es una IP de CGNAT (compartida).')

        elif self.ip == ipaddress.IPv4Address('255.255.255.255'):
            print(f'La dirección {self.ip} es una IP de Broadcast limitado.')

        elif self.ip.version == 6 and self.ip.ipv4_mapped is not None:
            print(f'La dirección {self.ip} es una IPv4 escrita en formato IPv6.')

        elif self.ip.is_global:
            print(f'La dirección {self.ip} es una IP Pública.')
        else:
            print(f'La dirección {self.ip} no se pudo clasificar.')


class subneteo_manual:
    def __init__(self):
        self.red_principal = None
        self.tam_subredes = []  # Lista de tamaño de subredes
        self.resultado = []

    def configurar(self, red_principal, tamaños_subredes):
        try:
            self.red_principal = ipaddress.IPv4Network(red_principal, strict=False)
        except ValueError:
            print("Esta dirección de red principal no es valdia.")
            return
        self.subredes = sorted(tamaños_subredes, reverse=True)  # Ordena de mayor a menor
        self.realizar_vlsm()

    def realizar_vlsm(self):
        ip_actual = self.red_principal.network_address
        for i, tamaño in enumerate(self.subredes):#enumerate permite recorrer y decir en que posicion esta
            bits_necesarios = math.ceil(math.log2(tamaño + 2))
            nueva_mascara = 32 - bits_necesarios

            try:
                subred = ipaddress.IPv4Network(f"{ip_actual}/{nueva_mascara}", strict=False)
                if not subred.subnet_of(self.red_principal): #verifica que la subred completa quepa en la red principal
                    print(f"No hay suficiente espacio para la subred {i + 1}.")
                    break
                hosts = list(subred.hosts())
                self.resultado.append({
                    'Subred': i + 1,
                    'Hosts': tamaño,
                    'Red': str(subred.network_address),
                    'Submáscara': str(subred.netmask),
                    'Primera IP': str(hosts[0]),
                    'Última IP': str(hosts[-1]),
                    'Broadcast': str(subred.broadcast_address)
                })
                ip_actual = subred.broadcast_address + 1
                if ip_actual not in self.red_principal: #Verifica si la ip esta dentro del rago de la red principal
                    print(f"No hay suficiente espacio para la subred {i + 1}.")
                    break
            except ValueError:
                print(f"No se pudo asignar subred {i + 1} con {tamaño} hosts.")
    def mostrar_resultados(self):
        if not self.resultado: #si la red principal era inválida no hay nada que mostrar
            return
        print('Resultados del Subneteo Manual con VLSM:\n')
        titulos = ['Subred', 'Hosts', 'Red', 'Submáscara', 'Primera IP', 'Última IP', 'Broadcast']
        print("".join(f"{sam:<16}" for sam in titulos))#Join es para juntar los nombres de los titulos pra imprimir bonito
        for fila in self.resultado:
            print("".join(f"{str(fila[sam]):<16}" for sam in titulos))

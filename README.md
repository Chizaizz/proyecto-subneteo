# Subneteo en Python

Programa de consola para trabajar con direcciones IP: calcular subredes, hacer subneteo manual con VLSM, verificar si una IP es utilizable, clasificar una IP y simplificar direcciones IPv6.

Proyecto final de colegio, desarrollado en 2025. En 2026 corregí varios errores del código original; los cambios están en la sección [Cambios](#cambios).

## Requisitos

- Python 3.7 o superior.
- No necesita instalar paquetes externos; usa solo la biblioteca estándar (`ipaddress` y `math`).

## Uso

Desde la carpeta que contiene `menu.py`:

```
python menu.py
```

## Opciones del menú

1. **Subneteo automático guiado:** indica cuántas subredes y cuántos hosts por subred necesitas, y opcionalmente un colchón de 10 % o 20 %. El programa elige el rango privado adecuado y calcula las subredes.
2. **Subneteo manual (VLSM):** indica la red principal (por ejemplo `192.168.10.0/24`) y la cantidad de hosts de cada subred.
3. **Verificar IP utilizable:** indica si una IP es ID de red, broadcast, host utilizable o no pertenece a la red.
4. **Identificar rango de IP:** clasifica una IP como loopback, multicast, APIPA, privada (clase A, B o C), pública, etc.
5. **Simplificador de IPv6:** muestra la dirección IPv6 en su forma comprimida.
6. **Salir.**

## Estructura

```
proyecto/
├── menu.py
└── modulo/
    ├── __init__.py
    └── funciones.py
```

## Cambios

### 2026: corrección de errores

- **Subneteo manual:** verifica que cada subred quepa completa dentro de la red principal. Antes podía mostrar subredes que se salían de ella.
- **Subneteo automático:** el cálculo del colchón usa aritmética entera. Antes, por un error de punto flotante, a veces pedía un host de más (por ejemplo, 1860 hosts con 10 % daba `/20` en vez de `/21`).
- **Subneteo automático:** si el número de hosts es demasiado grande, muestra un mensaje específico.
- **Verificar IP:** ya no se cuelga con IPv6 ni con redes grandes, porque usa `ip in red` en vez de recorrer todos los hosts.
- **Verificar IP:** una IP inválida muestra un solo mensaje.
- **Subneteo manual:** si la red principal es inválida, ya no muestra una tabla vacía.
- **Clasificador:** reconoce link-local IPv6, ULA, CGNAT, broadcast limitado e IPv4 escrita en formato IPv6.
- **Simplificador IPv6:** rechaza direcciones IPv4.
- **Menú:** al cerrar la entrada (Ctrl+D), el programa termina en vez de repetir el menú sin parar.

## Ideas para continuar

- Pruebas automáticas.
- Interfaz gráfica.

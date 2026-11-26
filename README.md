#   
  
# Generador de Cuartetos  
  
Programa desarrollado en Python para convertir expresiones matemáticas desde notación infija a notación postfija y generar su representación mediante cuartetos.  
  
## Características  
  
- Conversión de expresiones infijas a postfijas.  
- Análisis de precedencia de operadores.  
- Manejo de asociatividad derecha para el operador `^`.  
- Uso de pilas para procesar expresiones.  
- Generación automática de cuartetos.  
- Asignación de variables temporales para resultados intermedios.  
  
## Operadores admitidos  
  
| Operador | Operación |  
|---|---|  
| `+` | Suma |  
| `-` | Resta |  
| `*` | Multiplicación |  
| `/` | División |  
| `^` | Potencia |  
  
## Requisitos  
  
- Python 3.  
- Biblioteca estándar `re` de Python.  
  
## Ejecución  
  
Desde la terminal, ejecutar:  
  
```bash  
python generador_cuartetos.py  
```  
  
## Ejemplo  
  
**Expresión infija:**  
  
```text  
A + B * C ^ D - E  
```  
  
**Expresión postfija:**  
  
```text  
A B C D ^ * + E -  
```  
  
**Cuartetos generados:**  
  
| N.º | Operador | Operando 1 | Operando 2 | Resultado |  
|---|---|---|---|---|  
| 1 | ^ | C | D | R1 |  
| 2 | * | B | R1 | R2 |  
| 3 | + | A | R2 | R3 |  
| 4 | - | R3 | E | R4 |  
  
## Autora  
  
Desarrollado como práctica académica para la materia Diseño de Compiladores.  

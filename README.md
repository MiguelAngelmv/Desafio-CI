# Clever Internship — Desafío inicial

Solución en Python a los 3 ejercicios del desafío técnico de Clever Cloud.

## Estructura del repositorio

```
.
├── Suma de dígitos.py     # Ejercicio 1
├── Palíndromos.py         # Ejercicio 2
├── Ordenamiento.py        # Ejercicio 3
└── README.md
```

Cada archivo es independiente, se puede ejecutar directamente y contiene
sus propios casos de prueba de ejemplo.

## Cómo ejecutar

Requiere Python 3.8+ (no se necesitan librerías externas).

```bash
python3 Suma de dígitos.py
python3 Palíndromos.py  
python3 README.md
```

O bien, desde Visual Studio Code: clic derecho sobre el archivo y
selecciona **"Run Python File in Terminal"**.

## Ejercicio 1 — Suma de dígitos (`digits_sum.py`)

`digitsSum(inputInt: integer): integer`

- **Enfoque:** convertir el número a texto y sumar el valor de cada carácter/dígito.
- **Complejidad temporal:** O(d), donde d es la cantidad de dígitos del número (≈ O(log₁₀ n)).
- **Complejidad espacial:** O(d) por la cadena intermedia generada al convertir el número a texto.

## Ejercicio 2 — Palíndromos (`palindrome_checker.py`)

`isPalindrome(inputStr: string): boolean`

- **Enfoque:** técnica de dos punteros (uno al inicio, otro al final del string) que se acercan hacia el centro comparando caracteres.
- **Complejidad temporal:** O(n), donde n es la longitud del string.
- **Complejidad espacial:** O(1), solo se usan dos índices de tamaño constante.

## Ejercicio 3 — Ordenamiento (`integer_sort.py`)

`integerSort(inputArray: Array): Array`

- **Enfoque:** implementación propia de **Merge Sort** (sin usar `sort()`, `sorted()`, etc.). Se eligió por su rendimiento consistente y porque encaja naturalmente con el requisito de no modificar la lista original (siempre retorna listas nuevas).
- **Complejidad temporal:** O(n log n) en el mejor, promedio y peor caso.
- **Complejidad espacial:** O(n), por las listas auxiliares usadas durante la mezcla.
- La función **no modifica** la lista original recibida como argumento.

- Nombres descriptivos de variables y funciones (sin usar `x`, `y`, `z`, etc.).
- Docstrings en cada función explicando propósito, argumentos y retorno.
- Comentarios explicando el "porqué" en las partes clave del algoritmo.
- Casos de prueba de ejemplo incluidos en cada archivo (`run_example_cases`).

## Autor
Miguel Angel Morales Vásquez

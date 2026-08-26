"""
Ejercicio 3: Ordenamiento
"""

def integer_sort(input_array: list) -> list:
    """
    Ordena una lista de enteros de forma ascendente utilizando
    Merge Sort, devolviendo una nueva lista y sin modificar la
    lista original.

    Args:
        input_array (list): Lista de números enteros a ordenar.

    Returns:
        list: Nueva lista con los elementos ordenados de forma
            ascendente.

    Ejemplo:
        >>> integer_sort([5, -2, 10, 0, 3, -7])
        [-7, -2, 0, 3, 5, 10]
    """
    # Caso base: una lista de 0 o 1 elementos ya está ordenada.
    # Se devuelve una copia para nunca modificar la lista original.
    if len(input_array) <= 1:
        return list(input_array)

    middle_index = len(input_array) // 2
    left_half = input_array[:middle_index]
    right_half = input_array[middle_index:]

    # Se ordena recursivamente cada mitad.
    sorted_left_half = integer_sort(left_half)
    sorted_right_half = integer_sort(right_half)

    # Se combinan (mezclan) ambas mitades ya ordenadas.
    return _merge_sorted_halves(sorted_left_half, sorted_right_half)


def _merge_sorted_halves(left_half: list, right_half: list) -> list:
    """
    Combina dos listas ya ordenadas en una sola lista ordenada.

    Función auxiliar (privada) usada internamente por integer_sort.

    Args:
        left_half (list): Mitad izquierda, ya ordenada.
        right_half (list): Mitad derecha, ya ordenada.

    Returns:
        list: Nueva lista con todos los elementos ordenados.
    """
    merged_result = []
    left_index = 0
    right_index = 0

    # Se van comparando los elementos de ambas mitades y se agrega
    # el menor de los dos al resultado, avanzando el puntero
    # correspondiente.
    while left_index < len(left_half) and right_index < len(right_half):
        if left_half[left_index] <= right_half[right_index]:
            merged_result.append(left_half[left_index])
            left_index += 1
        else:
            merged_result.append(right_half[right_index])
            right_index += 1

    # Se agregan los elementos restantes (si los hay) de cada mitad.
    # Solo una de estas dos listas por extender tendrá elementos.
    merged_result.extend(left_half[left_index:])
    merged_result.extend(right_half[right_index:])

    return merged_result


def run_example_cases() -> None:
    """Ejecuta los casos de ejemplo proporcionados en el desafío."""
    example_cases = [
        ([5, -2, 10, 0, 3, -7], [-7, -2, 0, 3, 5, 10]),
    ]

    for input_value, expected_output in example_cases:
        actual_output = integer_sort(input_value)
        result_status = "OK" if actual_output == expected_output else "FALLÓ"
        print(
            f"integer_sort({input_value}) = {actual_output} "
            f"(esperado: {expected_output}) -> {result_status}"
        )

        # Se verifica explícitamente que la lista original no fue
        # modificada, como lo exige el requerimiento del desafío.
        original_unchanged = input_value == [5, -2, 10, 0, 3, -7]
        print(f"Lista original sin modificar: {original_unchanged}")


if __name__ == "__main__":
    run_example_cases()

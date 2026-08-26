"""
Ejercicio 2: Palíndromos
"""

def is_palindrome(input_text: str) -> bool:
    """
    Determina si un string es un palíndromo.

    Se utiliza el enfoque de dos punteros: uno que inicia al
    principio del string y otro al final, avanzando ambos hacia el
    centro mientras se comparan los caracteres correspondientes.

    Args:
        input_text (str): Cadena de texto a evaluar.

    Returns:
        bool: True si es palíndromo, False en caso contrario.

    Ejemplos:
        >>> is_palindrome("aabaa")
        True
        >>> is_palindrome("abac")
        False
        >>> is_palindrome("salas")
        True
    """
    left_pointer_index = 0
    right_pointer_index = len(input_text) - 1

    while left_pointer_index < right_pointer_index:
        # Si en algún momento los caracteres opuestos no coinciden,
        # el string no puede ser un palíndromo.
        if input_text[left_pointer_index] != input_text[right_pointer_index]:
            return False

        left_pointer_index += 1
        right_pointer_index -= 1

    # Si el ciclo termina sin encontrar diferencias, es un palíndromo.
    return True


def run_example_cases() -> None:
    """Ejecuta los casos de ejemplo proporcionados en el desafío."""
    example_cases = [
        ("aabaa", True),
        ("abac", False),
        ("salas", True),
    ]

    for input_value, expected_output in example_cases:
        actual_output = is_palindrome(input_value)
        result_status = "OK" if actual_output == expected_output else "FALLÓ"
        print(
            f'is_palindrome("{input_value}") = {actual_output} '
            f"(esperado: {expected_output}) -> {result_status}"
        )


if __name__ == "__main__":
    run_example_cases()

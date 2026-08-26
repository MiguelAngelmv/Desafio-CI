"""
Ejercicio 1: Suma de dígitos
"""
def digits_sum(input_number: int) -> int:
    """
    Calcula la suma de los dígitos de un número entero.

    Args:
        input_number (int): Número entero (puede ser positivo o negativo).

    Returns:
        int: Suma de todos los dígitos del número.

    Ejemplos:
        >>> digits_sum(999)
        27
        >>> digits_sum(9184501)
        28
        >>> digits_sum(12345)
        15
    """
    # Se usa el valor absoluto para que los números negativos también
    # puedan sumarse correctamente (el signo "-" no es un dígito).
    absolute_number = abs(input_number)

    # Convertimos el número a texto para poder recorrer cada dígito
    # de forma sencilla y legible.
    number_as_text = str(absolute_number)

    digits_total = 0
    for character_digit in number_as_text:
        # int(character_digit) convierte cada carácter individual
        # de vuelta a su valor numérico para poder sumarlo.
        digits_total += int(character_digit)

    return digits_total


def run_example_cases() -> None:
    """Ejecuta los casos de ejemplo proporcionados en el desafío."""
    example_cases = [
        (999, 27),
        (9184501, 28),
        (12345, 15),
    ]

    for input_value, expected_output in example_cases:
        actual_output = digits_sum(input_value)
        result_status = "OK" if actual_output == expected_output else "FALLÓ"
        print(
            f"digits_sum({input_value}) = {actual_output} "
            f"(esperado: {expected_output}) -> {result_status}"
        )


if __name__ == "__main__":
    run_example_cases()

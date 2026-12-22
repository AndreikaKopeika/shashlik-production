"""Распределение целых кусков без привилегий для автора кода."""

import argparse


def split_portions(pieces: int, guests: int) -> tuple[int, int]:
    """Вернуть порцию каждого гостя и остаток на общем блюде."""
    if type(pieces) is not int or type(guests) is not int:
        raise TypeError("Количество кусков и гостей должно быть целым.")
    if pieces < 0 or guests < 1:
        raise ValueError("Нужно хотя бы одно место за столом и неотрицательный запас.")
    return divmod(pieces, guests)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pieces", type=int, help="Сколько кусков на блюде")
    parser.add_argument("guests", type=int, help="Сколько гостей за столом")
    args = parser.parse_args()
    try:
        portion, remainder = split_portions(args.pieces, args.guests)
    except ValueError as error:
        parser.error(str(error))
    print(f"Каждому по {portion}, на общем блюде остаётся {remainder}.")

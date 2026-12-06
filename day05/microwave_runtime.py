from collections import deque
from pathlib import Path


def press(value: int, button: str) -> int:
    if button == "oct":
        return int(format(value, "o"))
    if button == "bksp":
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))

    return int(f"{value}{button}") if value else int(button)


def reachable_numbers(buttons: list[str]) -> set[int]:
    current = {0}
    reachable = {0}

    for _ in range(3):
        current = {press(value, button) for value in current for button in buttons}
        reachable.update(current)

    return reachable


def reachable_with_display_limit(buttons: list[str]) -> set[int]:
    reachable = {0}
    pending = deque([0])

    while pending:
        value = pending.popleft()
        for button in buttons:
            result = press(value, button)
            if result <= 9999 and result not in reachable:
                reachable.add(result)
                pending.append(result)

    return reachable


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    buttons = [token[1:-1] for token in input_path.read_text().split()]
    print(f"Parte 1: {sum(reachable_numbers(buttons))}")
    print(f"Parte 2: {sum(reachable_with_display_limit(buttons))}")


if __name__ == "__main__":
    main()

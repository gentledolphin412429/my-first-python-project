#!/usr/bin/env python3
"""A simple Python program that greets the world."""


def greet(name: str = "GitHub") -> str:
    return f"Hello, {name}! Welcome to my first repository."


def main() -> None:
    print(greet())


if __name__ == "__main__":
    main()

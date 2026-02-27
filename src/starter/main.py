"""Entry point for the starter application."""


def greet(name: str = "World") -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


def main() -> None:
    """Run the main application."""
    print(greet())


if __name__ == "__main__":
    main()

def make_greeting(name: str) -> str:
    """Return a greeting for a non-empty name."""
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must not be empty")
    return f"Hello, {cleaned}!"

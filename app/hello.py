def greet(name: str) -> str:
    name = name.strip()
    if not name:
        raise ValueError("Name cannot be blank")
    return f"Hello, {name}!"

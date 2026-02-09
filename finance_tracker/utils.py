def safe_int(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        print("Invalid number")
        return None
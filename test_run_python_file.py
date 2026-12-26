from functions.run_python_file import run_python_file


def test() -> None:
    result = run_python_file("calculator", "main.py")
    print(f"1 - {result}")
    print("")

    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(f"2 - {result}")
    print("")

    result = run_python_file("calculator", "tests.py")
    print(f"3 - {result}")
    print("")

    result = run_python_file("calculator", "../main.py")
    print(f"4 - {result}")
    print("")

    result = run_python_file("calculator", "nonexistent.py")
    print(f"5 - {result}")
    print("")

    result = run_python_file("calculator", "lorem.txt")
    print(f"6 - {result}")
    print("")


if __name__ == "__main__":
    test()
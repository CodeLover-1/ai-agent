from functions.get_file_content import get_file_content


def main():
    # Test truncation
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")

    # Test reading main.py
    print(get_file_content("calculator", "main.py"))

    # Test reading calculator.py
    print(get_file_content("calculator", "pkg/calculator.py"))

    # Test accessing outside working directory
    print(get_file_content("calculator", "/bin/cat"))

    # Test nonexistent file
    print(get_file_content("calculator", "pkg/does_not_exist.py"))


if __name__ == "__main__":
    main()
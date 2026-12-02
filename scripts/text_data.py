def read_from_file(filename: str) -> str:
    with open(filename, 'r') as file:
        return file.read()


def write_to_file(filename: str, content: str) -> None:
    with open(filename, 'a') as file:
        file.write(content)


def print_from_file(filename: str) -> None:
    with open(filename, 'r') as file:
        for line in file:
            print(line, end='')


def copy_to_file(source: str, destination: str) -> None:
    with open(source, 'rb') as source_file:
        with open(destination, 'wb') as new_file:
            new_file.write(source_file.read())


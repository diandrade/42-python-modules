def secure_archive(
    file_name: str,
    action: int = None,
    content: str = None,
) -> tuple[bool, str] | None:
    data: str
    message: str
    status: bool = False

    match action:
        case 0:
            try:
                with open(file_name, "r") as file:
                    data = file.read()
                    message = ("Using 'secure_archive' to read "
                               "from a regular file:")
                    status = True
            except FileNotFoundError:
                message = ("Using 'secure_archive' to "
                           "read from a nonexistent file: ")
                data = f"[Errno 2] No such file or directory: '{file_name}'"
            except PermissionError:
                message = ("Using 'secure_archive' to "
                           "read from an inaccessible file: ")
                data = f"[Errno 13] Permission denied: '{file_name}'"
            print(message)
            return status, data
        case 1:
            message = "Content successfully written to file"
            with open(file_name, "w") as file:
                file.write(content)
            print(
                "Using 'secure_archive' to write "
                "previous content to a new file:"
            )
            return True, message


def ft_vault_security() -> None:
    content: str = (
        "[FRAGMENT 001] Digital preservation protocols established 2087\n"
        "[FRAGMENT 002] Knowledge must survive the entropy wars\n"
        "[FRAGMENT 003] Every byte saved is a victory against oblivion\n"
    )

    print("=== Cyber Archives Security ===\n")
    print(f"{secure_archive("ncient_text.txt", 0, None)}\n")
    print(f"{secure_archive("/etc/master.passwd", 0, None)}\n")
    print(f"{secure_archive("ancient_text.txt", 0, None)}\n")
    print(f"{secure_archive("new_fragment.txt", 1, content)}")


def main() -> None:
    ft_vault_security()


if __name__ == "__main__":
    main()

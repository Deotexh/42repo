#!/usr/bin/env python3


def secure_archive(filename: str,
                   op: str = 'r',
                   new_content: str = "") -> tuple[bool, str]:
    if ((not op == 'r') and (not op == 'w')):
        return (False, "Bad operation code")
    try:
        with open(filename, op) as file:
            if (op == 'r'):
                return (True, file.read())
            else:
                file.write(new_content)
                return (True, 'Content successfully written to file')
    except OSError as e:
        return (False, str(e))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print("")
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("forbidden_archive"))
    print("")
    print("Using 'secure_archive' with bad op code:")
    print(secure_archive("forbidden_archive", 'h'))
    print("")
    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive("secure_archive"))
    print("")
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("secure_archive", 'w', "Yoyo"))

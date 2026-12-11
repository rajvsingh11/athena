import hashlib


def calculate_sha256(file_path: str) -> str:

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        for block in iter(
            lambda: file.read(1024 * 1024),
            b"",
        ):

            sha256.update(block)

    return sha256.hexdigest()
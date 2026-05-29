import hashlib
import os
import stat


def compute_hash(filepath):
    sha256 = hashlib.sha256()

    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def create_vault_file(filepath, content):
    with open(filepath, "w") as f:
        f.write(content)

    # Give only owner read/write permission: 600
    os.chmod(filepath, stat.S_IRUSR | stat.S_IWUSR)

    return compute_hash(filepath)


def verify_file(filepath, expected_hash):
    actual_hash = compute_hash(filepath)

    if actual_hash == expected_hash:
        print("Verified: File is intact")
    else:
        print("Corrupted: File mismatch")
        print(f"Expected: {expected_hash}")
        print(f"Actual:   {actual_hash}")


if __name__ == "__main__":
    path = "/Users/niyanta/learning/secret.txt"
    content = "my salary is $200,000 in the U.S"

    hash1 = create_vault_file(path, content)
    print(f"File created. Hash: {hash1}")

    verify_file(path, hash1)

    with open(path, "a") as f:
        f.write('--actually its "300,000"')

    print("\nFile tampered with")
    verify_file(path, hash1)
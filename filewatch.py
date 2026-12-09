import hashlib
from pathlib import Path

def hash_file(filename):
    sha256 = hashlib.sha256()

    try:
        with open(filename, "rb") as file:
            while True:
                ch = file.read(4096) # Chunk
                if not ch:
                    break
                sha256.update(ch)
        return sha256.hexdigest()
    except OSError as err:
        print(f"[!!] Cannot read {filename}, {error}")
        return None

def main():
    test_fold = Path(__file__).parent / "test_folder"
    if not test_fold.is_dir():
        print(f"[!!] test_folder does not exist")
        return
    for file_path in sorted(test_fold.iterdir()):
        if not file_path.is_file():
            continue

        file_hash = hash_file(file_path)

        if file_hash is not None:
            print(f"File: {file_path.name}\nSHA-256: {file_hash}")

if __name__ == "__main__":
    main()

import hashlib
from pathlib import Path
import argparse

def hash_file(filename, algorithm="sha256"):
    try:
        hasher = hashlib.new(algorithm)
        with open(filename, "rb") as file:
            while True:
                ch = file.read(4096) # Chunk
                if not ch:
                    break
                hasher.update(ch)
        return hasher.hexdigest()
    except OSError as err:
        print(f"[!!] Cannot read {filename}, {err}")
        return None

def main():
    parser = argparse.ArgumentParser(
        description="FileWatch"
        )
    parser.add_argument(
        "-a","--algorithm",
        choices=["sha256","sha1"],
        default="sha256",
        help="Hashing algorithm (sha1,sha256)"
    )

    args = parser.parse_args()
    
    test_fold = Path(__file__).parent / "test_folder"
    if not test_fold.is_dir():
        print(f"[!!] test_folder does not exist")
        return
    for file_path in sorted(test_fold.iterdir()):
        if not file_path.is_file():
            continue

        file_hash = hash_file(file_path, args.algorithm)

        if file_hash is not None:
            print(f"File: {file_path.name}\nAlgorithm: {args.algorithm.upper()}\nHash: {file_hash}")

if __name__ == "__main__":
    main()

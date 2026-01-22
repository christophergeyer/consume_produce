"""Generate 5 numbered files in data/, each 41 MB with random data."""

import os
import random

DATA_DIR = "data"
FILE_SIZE = 41 * 1024 * 1024  # 41 MB
NUM_FILES = 6
CHUNK_SIZE = 1024 * 1024  # Write in 1 MB chunks for efficiency

os.makedirs(DATA_DIR, exist_ok=True)

for i in range(NUM_FILES):
    path = os.path.join(DATA_DIR, f"file_{i}.bin")
    print(f"Creating {path} ({FILE_SIZE // (1024*1024)} MB) with random data...")

    # Seed with file index for reproducibility (optional)
    random.seed(i * 12345)

    with open(path, "wb") as f:
        bytes_written = 0
        while bytes_written < FILE_SIZE:
            # Generate random chunk
            chunk = random.randbytes(min(CHUNK_SIZE, FILE_SIZE - bytes_written))
            f.write(chunk)
            bytes_written += len(chunk)

    print(f"  Done: {os.path.getsize(path)} bytes")

print(f"\nCreated {NUM_FILES} files in {DATA_DIR}/")

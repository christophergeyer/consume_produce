"""Read chunk i from file i for each of 5 files.

With 8 MB chunk size:
- File 0: read from chunk 0 (offset 0)
- File 1: read from chunk 1 (offset 8 MB)
- File 2: read from chunk 2 (offset 16 MB)
- File 3: read from chunk 3 (offset 24 MB)
- File 4: read from chunk 4 (offset 32 MB)
"""

import os

DATA_DIR = "data"
CHUNK_SIZE = 8 * 1024 * 1024  # 8 MB
NUM_FILES = 5
READ_SIZE = 1024  # Read 1 KB from each chunk

for i in range(NUM_FILES):
    path = os.path.join(DATA_DIR, f"file_{i}.bin")
    offset = i * CHUNK_SIZE  # Chunk i starts at offset i * 8MB

    print(f"File {i}: reading {READ_SIZE} bytes from offset {offset} (chunk {i})")

    with open(path, "rb") as f:
        f.seek(offset)
        data = f.read(READ_SIZE)
        print(f"  Read {len(data)} bytes")

print("\nDone reading chunks.")

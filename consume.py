"""Read chunk i from file i for each of 5 files, XOR them together, output one file.

With 8 MB chunk size:
- File 0: read from chunk 0 (offset 0)
- File 1: read from chunk 1 (offset 8 MB)
- File 2: read from chunk 2 (offset 16 MB)
- File 3: read from chunk 3 (offset 24 MB)
- File 4: read from chunk 4 (offset 32 MB)

All read portions are XORed together into output.bin
"""

import os

DATA_DIR = "data"
OUTPUT_FILE = DATA_DIR + "/output.bin"
CHUNK_SIZE = 8 * 1024 * 1024  # 8 MB
NUM_FILES = 5
READ_SIZE = 1024  # Read 1 KB from each chunk

# Collect all chunks
chunks = []
for i in range(NUM_FILES):
    path = os.path.join(DATA_DIR, f"file_{i}.bin")
    offset = i * CHUNK_SIZE  # Chunk i starts at offset i * 8MB

    print(f"File {i}: reading {READ_SIZE} bytes from offset {offset} (chunk {i})")

    with open(path, "rb") as f:
        f.seek(offset)
        data = f.read(READ_SIZE)
        print(f"  Read {len(data)} bytes")
        chunks.append(data)

# XOR all chunks together
result = bytearray(chunks[0])
for chunk in chunks[1:]:
    for j in range(len(result)):
        result[j] ^= chunk[j]

# Write output
with open(OUTPUT_FILE, "wb") as f:
    f.write(result)

print(f"\nXORed {NUM_FILES} chunks into {OUTPUT_FILE} ({len(result)} bytes)")

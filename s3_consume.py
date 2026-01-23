"""Read chunk i from file i for each of 5 files using S3 Range GET, XOR them together.

Usage: python s3_consume.py s3://bucket/path/to/data/

With 8 MB chunk size:
- File 0: read from chunk 0 (offset 0)
- File 1: read from chunk 1 (offset 8 MB)
- File 2: read from chunk 2 (offset 16 MB)
- File 3: read from chunk 3 (offset 24 MB)
- File 4: read from chunk 4 (offset 32 MB)

All read portions are XORed together and saved to xor_result.bin.
"""

import sys
import boto3

CHUNK_SIZE = 8 * 1024 * 1024  # 8 MB
NUM_FILES = 5
READ_SIZE = 1024  # Read 1 KB from each chunk


def parse_s3_url(url: str) -> tuple:
    """Parse s3://bucket/key into (bucket, key)."""
    if not url.startswith("s3://"):
        raise ValueError(f"Invalid S3 URL: {url}")
    path = url[5:]
    parts = path.split("/", 1)
    bucket = parts[0]
    key = parts[1] if len(parts) > 1 else ""
    return bucket, key


def main():
    if len(sys.argv) != 2:
        print("Usage: python s3_consume.py s3://bucket/path/to/data/")
        sys.exit(1)

    s3_url = sys.argv[1].rstrip("/") + "/"
    bucket, key_prefix = parse_s3_url(s3_url)

    print(f"Reading from bucket: {bucket}, prefix: {key_prefix}")

    s3 = boto3.client("s3")

    # Collect all chunks using Range GET
    chunks = []
    for i in range(NUM_FILES):
        key = f"{key_prefix}file_{i}.bin"
        offset = i * CHUNK_SIZE  # Chunk i starts at offset i * 8MB
        end_byte = offset + READ_SIZE - 1  # Range is inclusive

        # S3 Range header format: bytes=start-end (inclusive)
        range_header = f"bytes={offset}-{end_byte}"

        print(f"File {i}: GET s3://{bucket}/{key} Range: {range_header}")

        response = s3.get_object(
            Bucket=bucket,
            Key=key,
            Range=range_header,
        )

        data = response["Body"].read()
        print(f"  Read {len(data)} bytes (Content-Range: {response.get('ContentRange', 'N/A')})")
        chunks.append(data)

    # XOR all chunks together
    result = bytearray(chunks[0])
    for chunk in chunks[1:]:
        for j in range(len(result)):
            result[j] ^= chunk[j]

    # Save result to local file
    output_file = "data/xor_result.bin"
    with open(output_file, "wb") as f:
        f.write(result)

    print(f"\nXORed {NUM_FILES} chunks ({len(result)} bytes)")
    print(f"Saved to: {output_file}")
    print(f"First 64 bytes hex: {result[:64].hex()}")


if __name__ == "__main__":
    main()

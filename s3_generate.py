"""Generate 6 numbered files and upload to S3, each 41 MB with random data.

Usage: python s3_generate.py s3://bucket/path/to/data/

Uploads include x-amz-meta-blake3 metadata for roar tracking.
"""

import sys
import random
import io
import boto3
import blake3

FILE_SIZE = 41 * 1024 * 1024  # 41 MB
NUM_FILES = 6
CHUNK_SIZE = 1024 * 1024  # Generate in 1 MB chunks for efficiency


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
        print("Usage: python s3_generate.py s3://bucket/path/to/data/")
        sys.exit(1)

    s3_url = sys.argv[1].rstrip("/") + "/"
    bucket, key_prefix = parse_s3_url(s3_url)

    print(f"Uploading to bucket: {bucket}, prefix: {key_prefix}")

    s3 = boto3.client("s3")

    for i in range(NUM_FILES):
        key = f"{key_prefix}file_{i}.bin"
        print(f"Creating s3://{bucket}/{key} ({FILE_SIZE // (1024*1024)} MB) with random data...")

        # Seed with file index for reproducibility
        random.seed(i * 12345)

        # Generate file content in memory
        buffer = io.BytesIO()
        bytes_written = 0
        while bytes_written < FILE_SIZE:
            chunk = random.randbytes(min(CHUNK_SIZE, FILE_SIZE - bytes_written))
            buffer.write(chunk)
            bytes_written += len(chunk)

        # Compute blake3 hash
        buffer.seek(0)
        file_hash = blake3.blake3(buffer.read()).hexdigest()
        buffer.seek(0)

        # Upload to S3 with blake3 metadata
        s3.upload_fileobj(
            buffer,
            bucket,
            key,
            ExtraArgs={'Metadata': {'blake3': file_hash}}
        )
        print(f"  Done: {FILE_SIZE} bytes, blake3: {file_hash[:16]}...")

    print(f"\nUploaded {NUM_FILES} files to {s3_url}")


if __name__ == "__main__":
    main()

# encrypt.py - XOR-encrypt a payload file so it can be hosted for --remote fetching.
# Usage: python encrypt.py <input.exe> <output.enc> [key_hex]
import sys

def main():
    if len(sys.argv) < 3:
        print(f"usage: {sys.argv[0]} <input> <output> [key_hex]")
        sys.exit(1)

    src, dst = sys.argv[1], sys.argv[2]
    key = int(sys.argv[3], 16) if len(sys.argv) > 3 else 0x77

    data = open(src, "rb").read()
    encrypted = bytes([b ^ key for b in data])
    open(dst, "wb").write(encrypted)

    print(f"Original:  {len(data)} bytes")
    print(f"Encrypted: {len(encrypted)} bytes (key 0x{key:02x})")

if __name__ == "__main__":
    main()

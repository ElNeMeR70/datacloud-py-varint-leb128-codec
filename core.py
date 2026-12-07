"""datacloud-py-varint-leb128-codec — Unsigned LEB128 / Protobuf base-128 varint encoder and decoder."""
def encode_uvarint(n):
    out = bytearray()
    while n >= 0x80:
        out.append((n & 0x7F) | 0x80); n >>= 7
    out.append(n); return bytes(out)
def decode_uvarint(buf):
    res = shift = 0
    for b in buf:
        res |= (b & 0x7F) << shift
        if not (b & 0x80): return res
        shift += 7

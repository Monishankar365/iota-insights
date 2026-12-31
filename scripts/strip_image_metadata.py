"""Remove nonvisual EXIF/IPTC/comments from web copies without decoding/re-encoding pixels.
Keeps ICC color profiles and provenance APP11 blocks. Refuses rotated EXIF images.
Original uploads remain in excluded local archives.
"""
import struct
from pathlib import Path


def check_orientation(exif):
    if exif.startswith(b'Exif\0\0'):
        exif = exif[6:]
    if exif[:2] not in (b'II', b'MM'):
        return
    endian = '<' if exif[:2] == b'II' else '>'
    offset = struct.unpack_from(endian + 'I', exif, 4)[0]
    count = struct.unpack_from(endian + 'H', exif, offset)[0]
    for i in range(count):
        entry = offset + 2 + i * 12
        tag, kind, length = struct.unpack_from(endian + 'HHI', exif, entry)
        if tag == 274 and kind == 3 and length == 1:
            orientation = struct.unpack_from(endian + 'H', exif, entry + 8)[0]
            if orientation != 1:
                raise ValueError('Non-default orientation: preserve this image for manual processing')


def strip(data):
    if data.startswith(b'\x89PNG\r\n\x1a\n'):
        result = data[:8]; pos = 8
        while pos + 12 <= len(data):
            length = int.from_bytes(data[pos:pos+4], 'big')
            end = pos + 12 + length; kind = data[pos+4:pos+8]
            if kind == b'eXIf': check_orientation(data[pos+8:end-4])
            # Only EXIF: leave other PNG metadata, including provenance, intact.
            if kind != b'eXIf': result += data[pos:end]
            pos = end
        return result
    if data.startswith(b'\xff\xd8'):
        result = data[:2]; pos = 2
        while pos + 4 <= len(data) and data[pos] == 255:
            marker = data[pos+1]
            if marker in (0xda, 0xd9): break
            length = int.from_bytes(data[pos+2:pos+4], 'big'); end = pos+2+length
            payload = data[pos+4:end]
            remove = marker in (0xe1, 0xed, 0xfe)
            if marker == 0xe1 and payload.startswith(b'Exif\0\0'): check_orientation(payload)
            if not remove: result += data[pos:end]
            pos = end
        return result + data[pos:]
    return data


if __name__ == '__main__':
    changed = 0
    for path in Path('src/assets/images').iterdir():
        before = path.read_bytes(); after = strip(before)
        if before != after:
            path.write_bytes(after); changed += 1
    print(f'Removed nonvisual metadata from {changed} web image copies; encoded image data unchanged.')

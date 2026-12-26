#!/usr/bin/env python3
"""Build the triple-mod UIhud.pak from the player's own UIhud.pak.

The merged pak differs from both the stock pak and the Chinese-localized
pak in exactly two of its 101 members:
  #27  the co-op NIF texture (from em2coop, MIT)
  #75  hud.gfx with the Chinese font/text (newbility, CC BY-NC-SA 4.0)
       and em2coop's split-screen HUD tags merged at tag level

This script ships only those two members (in their stored form) and
rebuilds the pak around the player's own copy, so no Disney game file
is redistributed. The result is pinned by SHA-256.

  build_merged_uihud.py <your UIhud.pak> <output UIhud.pak>
"""
import hashlib
import struct
import sys
from pathlib import Path

STOCK_SHA = '1c6fce6db99d9fcab892a7c841d9cbabf2a8ba6db306c088298d9bf56678d246'
CN_SHA = '565a03efa030a899bd92d5f2acd33ba586779a185731be7363e3491ca1263e99'
MERGED_SHA = '853d23b66f45e8307a91a4e99d59941088c7b349f907e55660ff8c0cddf4f7bc'
MEMBER27_UNCOMP = 16662
MEMBER75_UNCOMP = 947983
PATCHES = Path(__file__).resolve().parent.parent / 'patches'


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def parse(d):
    data_start = d.find(b'Gamebryo')
    if data_start < 0:
        raise ValueError('not a UIhud.pak (Gamebryo marker missing)')
    recs = []
    for i in range(101):
        off = 0x20 + i * 24
        recs.append(list(struct.unpack('<6I', d[off:off + 24])))
    members = []
    pos = data_start
    for r in recs:
        members.append(d[pos:pos + r[2]])
        pos += r[3]
    if pos != len(d):
        raise ValueError('pak layout mismatch')
    return data_start, recs, members


def build(base_path, out_path):
    d = Path(base_path).read_bytes()
    digest = sha256(d)
    if digest not in (STOCK_SHA, CN_SHA):
        sys.exit(f'UIhud.pak SHA-256 is {digest}\n'
                 'Expected the stock pak or the Chinese-localized pak.\n'
                 'Restore the game files in Steam (verify integrity) and '
                 'reinstall the Chinese localization first.')
    data_start, recs, members = parse(d)
    m27 = (PATCHES / 'member27_stored.bin').read_bytes()
    m75 = (PATCHES / 'member75_stored.bin').read_bytes()
    out_recs = [list(r) for r in recs]
    out_recs[27][1] = MEMBER27_UNCOMP
    out_recs[27][2] = len(m27)
    out_recs[27][3] = (len(m27) + 15) & ~15
    out_recs[75][1] = MEMBER75_UNCOMP
    out_recs[75][2] = len(m75)
    out_recs[75][3] = (len(m75) + 15) & ~15
    head = bytearray(d[:data_start])
    for i, r in enumerate(out_recs):
        struct.pack_into('<6I', head, 0x20 + i * 24, *r)
    body = bytearray()
    for i, r in enumerate(out_recs):
        data = m27 if i == 27 else m75 if i == 75 else members[i]
        if len(data) != r[2]:
            raise ValueError(f'member {i} size mismatch')
        body += data
        body += b'\x00' * (r[3] - r[2])
    out = bytes(head) + bytes(body)
    if sha256(out) != MERGED_SHA:
        sys.exit('internal error: built pak does not match the verified '
                 'merged SHA-256, nothing was written')
    Path(out_path).write_bytes(out)
    print(f'OK: merged UIhud.pak written ({len(out)} bytes, '
          f'SHA-256 verified)')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build(sys.argv[1], sys.argv[2])

#!/usr/bin/env python3
"""Build a standalone H188A v0.2 RAM newc archive from a trusted rootfs tar.

Keep init-ram and make-usb.py beside this script. No build tree, root
privileges, extraction or hardware access required. Use an unused output path.
"""
import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import runpy
import stat
import subprocess
import tarfile


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def entries(tar, guard):
    out = {}
    seen = set()
    for m in tar:
        p = PurePosixPath(m.name)
        require(not p.is_absolute() and '..' not in p.parts, 'Unsafe path ' + m.name)
        name = str(p)
        if name == '.':
            require(m.isdir(), 'Unexpected root member')
            continue
        require(name not in seen, 'Duplicate member ' + name)
        seen.add(name)
        if name == 'etc/h188a-usbroot-id':
            continue
        require(not name.startswith('dev/'), 'Unexpected device entry ' + name)
        mode = m.mode & 0o7777
        if m.isdir():
            out[name] = (stat.S_IFDIR | mode, b'', 0, 0)
        elif m.issym():
            out[name] = (stat.S_IFLNK | 0o777, os.fsencode(m.linkname), 0, 0)
        elif m.isreg() or m.islnk():
            with tar.extractfile(m) as stream:
                out[name] = (stat.S_IFREG | mode, stream.read(), 0, 0)
        else:
            raise SystemExit('Unsupported file ' + name)

    for name in list(out):
        for parent in PurePosixPath(name).parents:
            if str(parent) != '.':
                item = out.setdefault(str(parent), (0o40755, b'', 0, 0))
                require(stat.S_ISDIR(item[0]), 'Non-directory parent ' + str(parent))

    for name in ('sys', 'dev', 'proc', 'tmp'):
        require(name in out and stat.S_ISDIR(out[name][0]), 'Missing directory ' + name)
    for name in ('init', 'bin/sh', 'bin/busybox', 'bin/mount', 'bin/umount',
                 'bin/sleep', 'sbin/init', 'etc/preinit'):
        require(name in out and not stat.S_ISDIR(out[name][0]) and out[name][0] & 0o111,
                'Missing executable ' + name)
    require('init.openwrt' not in out, 'init.openwrt collision')
    require(out['init'][1] not in (b'init', b'/init', b'./init'), 'Recursive init')
    out['init.openwrt'] = out.pop('init')
    out['init'] = (0o100755, guard, 0, 0)
    out['dev/console'] = (0o20600, b'', 5, 1)
    out['dev/null'] = (0o20666, b'', 1, 3)
    return out


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('rootfs', type=Path)
    cli.add_argument('output', type=Path)
    cli.add_argument('--reference', type=Path, help='Require byte-for-byte agreement')
    args = cli.parse_args()
    base = Path(__file__).resolve().parent
    # Reuse the verified USB packer without running its USB command line.
    pack = runpy.run_path(str(base / 'make-usb.py'))['pack']
    guard = (base / 'init-ram').read_bytes()
    require(guard.startswith(b'#!/bin/sh') and b'exec /init.openwrt' in guard,
            'Unexpected init-ram entry point')
    subprocess.run(['sh', '-n'], input=guard, check=True)
    with tarfile.open(args.rootfs, 'r:*') as tar:
        files = entries(tar, guard)
    data = pack(files)
    require(guard in data and b'H188A_USBROOT_' not in data, 'Guard missing or USB marker present')
    ref = args.reference.read_bytes() if args.reference else None
    with args.output.open('xb') as stream:
        stream.write(data)
    print(len(files), 'entries,', len(data), 'bytes')
    print(hashlib.sha256(data).hexdigest(), args.output)
    if ref is not None:
        print(hashlib.sha256(ref).hexdigest(), args.reference)
        require(data == ref, 'CPIO differs. Keep the candidate for comparison.')
        print('EXACT CPIO MATCH')


if __name__ == '__main__':
    main()

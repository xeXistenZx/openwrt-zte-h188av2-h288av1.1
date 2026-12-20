#!/usr/bin/env python3
"""Build the H188A v0.2 USB bootstrap newc archive from a trusted rootfs tar.
Requires Python 3, sh and GNU readelf. No extraction, root or device access.
"""
import argparse
import hashlib
import os
from pathlib import Path
import posixpath as pp
import re
import subprocess
import tarfile
import tempfile


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def pack(entries):
    """Preserve USB-03 ordering, inode numbering, device fields and padding."""
    buf = bytearray()

    def append(data):
        buf.extend(data)
        buf.extend(bytes(-len(buf) % 4))

    items = sorted(entries.items()) + [('TRAILER!!!', (0, b'', 0, 0))]
    for ino, (path, (mode, data, major, minor)) in enumerate(items, 1):
        name = path.encode() + b'\0'
        fields = (ino, mode, 0, 0, 2 if mode == 0o40755 else 1, 0,
                  len(data), 0, 1, major, minor, len(name), 0)
        append(b'070701' + ''.join('%08x' % x for x in fields).encode() + name)
        append(data)
    buf.extend(bytes(-len(buf) % 512))
    return buf


def build(tar, init):
    script = init.decode()
    marker = re.findall(r"'(H188A_USBROOT_[\w-]+)'", script)
    modules = re.findall(r'for mod in ([\w -]+); do', script)
    versions = re.findall(r'/lib/modules/([\w.+-]+)/\$mod\.ko', script)
    require(len(marker) == len(modules) == len(versions) == 1,
            'Expected the v0.2 init-usb marker, module loop and kernel version')
    files = {}
    for member in tar:
        path = pp.normpath('/' + member.name.lstrip('/'))
        require(path not in files, 'Duplicate archive member ' + path)
        files[path] = member

    def read(path):
        member = files.get(path)
        require(member and (member.isfile() or member.islnk()),
                'Missing or invalid rootfs file ' + path)
        with tar.extractfile(member) as stream:
            return stream.read()

    require(read('/etc/h188a-usbroot-id').rstrip(b'\n') == marker[0].encode(),
            'USB root marker differs from init-usb')
    out = {}

    def add(path, mode=0o40755, data=b'', major=0, minor=0):
        path = path.lstrip('/')
        parent = pp.dirname(path)
        if parent and parent not in out:
            add(parent)
        out[path] = (mode, data, major, minor)

    for directory in 'dev proc sys newroot tmp etc'.split():
        add(directory)
    add('dev/console', 0o20600, b'', 5, 1)
    add('dev/null', 0o20666, b'', 1, 3)
    add('init', 0o100755, init)

    def include(path, chain=()):
        path = pp.normpath('/' + path.lstrip('/'))
        require(path not in chain, 'Symlink loop at ' + path)
        if path.lstrip('/') in out:
            return
        require(path in files, 'Missing USB dependency ' + path)
        member = files[path]
        if member.issym():
            target = pp.join(pp.dirname(path), member.linkname)
            include(target, chain + (path,))
            add(path, 0o120777, member.linkname.encode())
            return
        data = read(path)
        require(data.startswith(b'\x7fELF\x01\x02') and data[18:20] == b'\0\x08',
                'Expected big-endian MIPS32 ELF ' + path)
        module = path.endswith('.ko')
        add(path, 0o100644 if module else 0o100755, data)
        if module:
            return
        with tempfile.NamedTemporaryFile() as temp:
            temp.write(data)
            temp.flush()
            info = subprocess.check_output(['readelf', '-Wld', temp.name],
                                           text=True, env=dict(os.environ, LC_ALL='C'))
        for dep in re.findall(r'Requesting program interpreter: ([^]]+)', info):
            include(dep)
        for dep in re.findall(r'\(NEEDED\).*?\[([^]]+)\]', info):
            include('/lib/' + dep if '/lib/' + dep in files else '/usr/lib/' + dep)

    include('/bin/busybox')
    for app in 'sh cat ls mkdir mknod mount sleep umount grep'.split():
        add('bin/' + app, 0o120777, b'busybox')
    add('sbin/switch_root', 0o120777, b'../bin/busybox')
    include('/sbin/insmod')
    for mod in modules[0].split():
        include('/lib/modules/' + versions[0] + '/' + mod + '.ko')
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('rootfs', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--reference', type=Path, help='Compare with a known CPIO')
    args = parser.parse_args()
    init = Path(__file__).resolve().with_name('init-usb').read_bytes()
    subprocess.run(['sh', '-n'], input=init, check=True)
    with tarfile.open(args.rootfs, 'r:*') as tar:
        entries = build(tar, init)
    data = pack(entries)
    with args.output.open('xb') as stream:
        stream.write(data)
    print(len(entries), 'entries,', len(data), 'bytes')
    print(hashlib.sha256(data).hexdigest(), args.output)
    if args.reference:
        ref = args.reference.read_bytes()
        print(hashlib.sha256(ref).hexdigest(), args.reference)
        require(data == ref, 'CPIO differs. Keep the candidate for comparison. Do not boot it.')
        print('EXACT CPIO MATCH')


if __name__ == '__main__':
    main()

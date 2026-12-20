#!/usr/bin/env python3
"""Package the trusted, finished OpenWrt root-econet tree for H188A v0.2.

Use a clean build directory, never a running system or mounted USB root.
Run after the build has finished. No extraction or superuser access needed.
The optional RC1 reference is read only for comparison, never for packaging.
"""
import argparse
import gzip
import hashlib
import io
import os
from pathlib import Path, PurePosixPath
import re
import stat
import tarfile

MARKER = 'etc/h188a-usbroot-id'
MOUNTS = ('dev', 'sys', 'proc', 'tmp', 'rom', 'overlay', 'mnt')
DENY = {MARKER, 'etc/config/wireless', 'etc/usb03-test', 'etc/board.json',
        'etc/urandom.seed', 'etc/dropbear/authorized_keys', 'etc/uhttpd.key',
        'etc/h188a-persistence-test', 'root/.ssh', 'etc/ssh/authorized_keys',
        'init.openwrt', 'etc/dropbear/dropbear_rsa_host_key'}


def check(ok, reason):
    if not ok:
        raise SystemExit('STOP: ' + reason)


def marker_bytes():
    script = Path(__file__).resolve().with_name('init-usb').read_bytes()
    ids = re.findall(rb"'(H188A_USBROOT_[a-f0-9-]{36})'", script)
    check(len(ids) == 1, 'Expected one USB root marker in init-usb')
    return ids[0] + b'\n'


def inspect(name, data):
    if name == 'etc/shadow':
        roots = [line.split(b':')[1] for line in data.splitlines() if line.startswith(b'root:')]
        check(roots in ([b''], [b'!'], [b'*'], [b'x']), 'Unexpected root password field')
    # ELF readers/writers may store individual PEM delimiters as C strings.
    # Inspect every occurrence, including later ones in the same binary.
    for match in re.finditer(rb'-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----', data):
        tail = data[match.end():match.end() + 16]
        if data.startswith(b'\x7fELF') and re.match(rb'[ \t\r\n]*\x00', tail):
            continue
        raise SystemExit('STOP: Possible private key in ' + name)


def package(root, epoch):
    marker = marker_bytes()
    nodes = {'.': root}
    # scandir does not follow symlink directories when follow_symlinks is false.
    def walk(folder):
        with os.scandir(folder) as entries:
            for entry in entries:
                path = Path(entry.path)
                name = path.relative_to(root).as_posix()
                check(name not in DENY and not name.startswith(('root/.ssh/', 'etc/ssh/ssh_host_'))
                      and not name.endswith(('_host_key', '.pem.key')), 'Unexpected path ' + name)
                check(not name.startswith(('dev/', 'proc/', 'sys/')), 'Unexpected runtime path ' + name)
                nodes[name] = path
                if entry.is_dir(follow_symlinks=False):
                    walk(path)
    walk(root)
    for name in ('etc', 'bin', 'sbin'):
        check(name in nodes and stat.S_ISDIR(nodes[name].lstat().st_mode), 'Missing directory ' + name)
    for name in MOUNTS:
        path = nodes.setdefault(name, None)
        check(path is None or stat.S_ISDIR(path.lstat().st_mode), 'Invalid mount point ' + name)
    for name in ('init', 'bin/busybox', 'bin/sh', 'sbin/init', 'etc/preinit'):
        check(name in nodes and nodes[name].lstat().st_mode & 0o111, 'Missing executable ' + name)
    check('etc/shadow' in nodes and stat.S_ISREG(nodes['etc/shadow'].lstat().st_mode),
          'Expected regular etc/shadow')
    result = io.BytesIO()
    with gzip.GzipFile(fileobj=result, mode='wb', filename='', mtime=0, compresslevel=9) as gz:
        with tarfile.open(fileobj=gz, mode='w|', format=tarfile.PAX_FORMAT) as archive:
            def emit(item, data=None):
                item.uid = item.gid = 0
                item.uname = item.gname = 'root'
                item.mtime = epoch
                item.pax_headers = {}
                archive.addfile(item, io.BytesIO(data) if data is not None else None)

            for name, path in sorted(nodes.items()):
                if path is None:
                    item = tarfile.TarInfo(name)
                    item.type = tarfile.DIRTYPE
                    item.mode = 0o755
                else:
                    item = archive.gettarinfo(str(path), arcname=name)
                check(item is not None and (item.isdir() or item.issym() or item.islnk() or item.isreg()),
                      'Unsupported type ' + name)
                if name == 'tmp':
                    item.mode = 0o1777
                data = None
                if item.isreg():
                    data = path.read_bytes()
                    check(len(data) == item.size, 'File changed during packaging ' + name)
                    inspect(name, data)
                emit(item, data)
            item = tarfile.TarInfo(MARKER)
            item.size = len(marker)
            item.mode = 0o644
            emit(item, marker)
    return result.getvalue()


def manifest(stream):
    # Compare the extracted tree, including hard-link groups, without extraction.
    rows, groups, aliases = {}, {}, {}
    with tarfile.open(fileobj=stream, mode='r:gz') as tar:
        for item in tar:
            path = PurePosixPath(item.name)
            name = str(path)
            check(not path.is_absolute() and '..' not in path.parts and name not in rows,
                  'Invalid or duplicate member ' + name)
            kind, payload = item.type, None
            if item.isreg() or item.islnk():
                kind = tarfile.REGTYPE
                group = aliases[str(PurePosixPath(item.linkname))] if item.islnk() else name
                aliases[name] = group
                groups.setdefault(group, []).append(name)
                with tar.extractfile(item) as f:
                    payload = hashlib.sha256(f.read()).digest()
            elif item.issym():
                payload = item.linkname
            rows[name] = (kind, item.mode, item.uid, item.gid, payload)
    for members in groups.values():
        links = tuple(sorted(members)) if len(members) > 1 else ()
        for name in members:
            rows[name] += (links,)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--reference', type=Path, help='Compare with a trusted RC1 tar.gz')
    parser.add_argument('--epoch', type=int, default=os.getenv('SOURCE_DATE_EPOCH', '0'))
    args = parser.parse_args()
    root = args.root.resolve(strict=True)
    check(root.is_dir() and root != Path('/') and not os.path.ismount(root), 'Use an OpenWrt build tree')
    check(root not in args.output.resolve().parents, 'Write outside the input tree')
    check(not args.output.exists() and not args.output.is_symlink(), 'Output exists')
    check(args.epoch >= 0, 'Invalid timestamp')
    data = package(root, args.epoch)
    actual = manifest(io.BytesIO(data))
    check(all(row[2:4] == (0, 0) for row in actual.values()), 'Unexpected ownership')
    check(actual[MARKER][4] == hashlib.sha256(marker_bytes()).digest(), 'Marker mismatch')
    with args.output.open('xb') as out:
        out.write(data)
    print(len(actual), 'entries,', len(data), 'compressed bytes')
    print(hashlib.sha256(data).hexdigest(), args.output)
    if args.reference:
        with args.reference.open('rb') as f:
            ref = manifest(f)
        changes = []
        for name in sorted(actual.keys() | ref.keys()):
            if name not in actual:
                reason = 'missing'
            elif name not in ref:
                reason = 'extra'
            else:
                if actual[name] == ref[name]:
                    continue
                fields = ('type', 'mode', 'uid', 'gid', 'contents/link', 'hardlinks')
                reason = ','.join(k for k, a, b in zip(fields, actual[name], ref[name]) if a != b)
            changes.append((name, reason))
        for name, reason in changes[:30]:
            print(reason, repr(name))
        check(not changes, f'{len(changes)} rootfs differences. Keep candidate for review.')
        print('ROOTFS MATCH (ignoring timestamps, member order and archive encoding)')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""H188A V2 v0.2 isolated source preparation and candidate builder. No device I/O.
Run from a trusted OpenWrt source root as a regular user. Check mode is temporary.
Stage mode writes a new review tree only. Build mode requires a fresh work path.
"""
import argparse, sys
from pathlib import Path
import hashlib, os, re, shutil, subprocess, tempfile

P = Path('target/linux/econet/patches-6.18')
MK = P.parent / 'image/en751627.mk'
DTS = P.parent / 'dts/en751627_zte_h188a-v2.dts'
OVER = Path('scripts/h188a/patches-6.18')
PATCH = {
 '917-h188a-restricted-spi-nand.patch':'4859f1c033f7eb5dccd17275d59ab165fcc5d9f8811c1efc044f09d7414c4b75',
 '918-h188a-factory-data.patch':'77fb2eda8cc5075708b088bd8b482646a6fa50192e3768b03725a4c36272051a'}
DRIVERS = {
 'drivers/spi/spi-airoha-snfi.c':('f9ddbe4c96f74c939027be5de1d375b7c9079159713592e99d57d48541b640f7','912338236168901b882fb81e824dd0a88d9f7286f0c67e1715cfb33927d0dcf4'),
 'drivers/mtd/nand/spi/core.c':('c3516ba569fd46750861e8d12cf3876a66838c7f33b30e3803dbfae46f212d8b','940ac242a04ea14d69dca3b07ce02aa165860c23f37c5f4b8c45d3a5508c6d4e')}

def need(ok, why):
    if not ok:
        raise SystemExit('STOP: '+str(why))

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def checkpatches(folder):
    for name, expected in PATCH.items():
        p = folder/name
        need(p.is_file() and not p.is_symlink() and digest(p)==expected, p)

H = Path('scripts/h188a')
DEVICE = H/'h188a-device.mk'
CFG = Path('configs/h188a-v0.2.config')
FEEDS = Path('configs/feeds-v0.2.conf')
SELECT = Path('configs/h188a-v0.2-feed-selection.txt')
TARGET = Path('build_dir/target-mips_24kc_musl')
K = TARGET/'linux-econet_en751627'
OUT = Path('bin/targets/econet/en751627')
REV, EPOCH = 'r0+8-a19275e331', '1793294484'
COMMON = 'eb024e53ee846470c83cfbff759d559cc7d4270c3dd5f762a00f047f7e1eb127'
DT = 'cc8cbde9a9900879f7247b3c75cbc50ffa915c6bc874bd1eed984a031715f48c'
CHECK = {
    CFG:'9e828e49111987447ebe1915d533a328b4a92a53e05eac3f839079bb070cce0f',
    FEEDS:'88b304d9e009375216883bf70e87cd3e1d96b4fadf8b96c3be13b7cc5821bab1',
    H/'init-ram':'34b747c26c633dcb31ce2b303e2a0e7ed509cb06799d3b3a5d3b809a055da71f',
    H/'init-usb':'296053668d47377e01101dbe1f18255d338ece86359e6c5f2a05926e912136b5',
    H/'make-usb.py':'6acf4c8443d87333c8dd628a162066597ded0df4dcac08ec028472bd4b484ef0',
    H/'make-ram.py':'56675cf65f3a749855dce5bb1acf37d481810fc8943141e3785b96987baa801d',
    H/'make-rootfs.py':'09097b57e234383d21333a076a2e14d22d69c4a9296d7b7b0d58be01ea8461b8'}

def run(root,*cmd,log=None):
    if log is None:
        subprocess.run(cmd,cwd=root,check=True)
        return
    print('Running',*cmd,flush=True)
    with log.open('wb') as f:
        result=subprocess.run(cmd,cwd=root,stdout=f,stderr=subprocess.STDOUT)
    if result.returncode:
        with log.open('rb') as f:
            f.seek(max(0,log.stat().st_size-4000))
            print(f.read().decode(errors='replace'))
        raise SystemExit('STOP: failed step '+log.name)

def snapshot(src,dst):
    # Only a clean source checkout or export is supported. Exclude build products.
    skip=set('.git .config .config.old feeds feeds.conf bin build_dir dl staging_dir tmp logs files key-build key-build.pub private-key.pem public-key.pem version version.date'.split())
    def ignore(directory,names):
        rel=Path(directory).relative_to(src)
        if rel==Path('.'):
            return skip | {n for n in names if n.startswith(('.config','key-build'))}
        if rel==Path('package'):
            return {'feeds'}
        return {'.git','__pycache__'}
    need(not (src/'files').exists() or not any((src/'files').iterdir()),'Unexpected root files overlay')
    shutil.copytree(src,dst,symlinks=True,ignore=ignore)
    for p in [P,MK,DTS,H,*CHECK,SELECT,Path('package/base-files/Makefile')]:
        need((dst/p).resolve()==dst/p,'Symlink in input '+str(p))
    for p,h in CHECK.items():
        need(digest(dst/p)==h,'Unexpected input '+str(p))
    need(not (dst/P/'series').exists(),'Patch series needs review')
    if not (dst/DEVICE).exists():
        checkpatches(dst/P)
        mk=(dst/MK).read_text()
        tag='# ZTE ZXHN H188A V2'
        need(mk.count(tag)==1 and mk.count('TARGET_DEVICES += ')==2,'Unexpected profile layout')
        shared,profile=mk.split(tag)
        need(profile.strip().endswith('TARGET_DEVICES += zte_h188a-v2'),'H188A must be last')
        (dst/OVER).mkdir()
        for name in PATCH:
            (dst/P/name).rename(dst/OVER/name)
        (dst/DEVICE).write_text(tag+profile)
        (dst/MK).write_text(shared.rstrip()+'\n')
    checkpatches(dst/OVER)
    need(len(list((dst/P).glob('*.patch')))==78 and not list((dst/P).glob('*h188a*')),'Shared patch set')
    need('h188a' not in (dst/MK).read_text().lower(),'Unexpected shared profile')
    profiles(dst,'zyxel_ex3301-t0')
    helper=dst/H/'build.py'
    data=Path(__file__).read_bytes()
    if helper.exists():
        need(helper.is_file() and helper.read_bytes()==data,'Existing build.py differs')
    else:
        with helper.open('xb') as f:
            f.write(data)
        helper.chmod(0o755)
    print('PASS ordinary profile and 78 shared patches')

def profiles(dst,expected):
    result=subprocess.check_output(['make','-rRsf','-'],cwd=dst,text=True,
        input='include '+str(MK)+'\n$(info $(strip $(TARGET_DEVICES)))\nall: ; @:\n')
    need(result.strip()==expected,'Profiles '+result)

def isolate(dst):
    checkpatches(dst/OVER)
    for name in PATCH:
        with (dst/P/name).open('xb') as f:
            f.write((dst/OVER/name).read_bytes())
    checkpatches(dst/P)
    mk=(dst/MK).read_text()
    head,sep,_=mk.partition('define Device/zyxel_ex3301-t0')
    need(sep and head.strip()=='TRX_ENDIAN := be','Review shared image settings')
    h=(dst/DEVICE).read_text()
    need('KERNEL_INITRAMFS := kernel-bin | append-dtb' in h and
         re.search(r'^ *IMAGES *:= *$',h,re.M),'Unexpected H188A image type')
    spi=re.findall(r'&spi_ctrl\s*\{([^}]*)\}',(dst/DTS).read_text())
    need(len(spi)==1 and re.findall(r'compatible\s*=\s*([^;]*);',spi[0])==
         ['"zte,h188a-snfi-ro-id"'] and 'status = "okay"' in spi[0], 'Restricted SPI compatible')
    (dst/MK).write_text(head+h)
    profiles(dst,'zte_h188a-v2')
    for name,value in [('version',REV),('version.date',EPOCH)]:
        with (dst/name).open('x') as f:
            f.write(value+'\n')
    # Scope the tested release override to this disposable base-files recipe.
    p=dst/'package/base-files/Makefile'
    data=p.read_text()
    need(data.count('PKG_RELEASE:=$(COMMITCOUNT)')==1,'Unexpected base-files recipe')
    p.write_text(data.replace('PKG_RELEASE:=$(COMMITCOUNT)','PKG_RELEASE:=1'))
    for cmd,want in [('getver.sh',REV),('get_source_date_epoch.sh',EPOCH)]:
        need(subprocess.check_output(['./scripts/'+cmd],cwd=dst,text=True).strip()==want,cmd)
    print('PASS H188A profile only, both patch hashes, restricted DTS and version inputs')

def configure(dst,local):
    shutil.copyfile(dst/FEEDS,dst/'feeds.conf')
    feeds=dst/'feeds'
    feeds.mkdir()
    names=set()
    for line in (dst/FEEDS).read_text().splitlines():
        if not line.startswith('src-git '):
            continue
        _,name,spec=line.split()
        url,rev=spec.rsplit('^',1)
        repo=feeds/name
        if local:
            need((local/name/'.git').exists(), 'Missing local feed '+name)
            run(dst,'git','clone','-q','--no-local','--no-checkout',str(local/name),str(repo))
        else:
            run(dst,'git','init','-q',str(repo))
            run(repo,'git','remote','add','origin',url)
            run(repo,'git','fetch','-q','--depth=1','origin',rev)
        run(repo,'git','checkout','-q','--detach',rev)
        need(subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip()==rev,name)
        names.add(name)
    need(names==set('packages luci telephony routing video'.split()),'Feed list')
    run(dst,'./scripts/feeds','update','-i',log=dst.parent/'index.log')
    count=0
    for line in (dst/SELECT).read_text().splitlines():
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        path=Path(line.strip())
        need(path.parts[0] in ('packages','luci') and '..' not in path.parts,'Feed path')
        src=feeds/path
        need((src/'Makefile').is_file(),src)
        link=dst/'package/feeds'/path.parts[0]/path.name
        link.parent.mkdir(parents=True,exist_ok=True)
        link.symlink_to(os.path.relpath(src,link.parent))
        count+=1
    need(count==22,'Expected 22 links')
    shutil.copyfile(dst/CFG,dst/'.config')
    run(dst,'make','defconfig',log=dst.parent/'defconfig.log')
    cfg=dst/'.config'
    print('Expanded configuration SHA256',digest(cfg))
    need(digest(cfg)==COMMON,
         'Unexpected isolated H188A configuration')
    print('PASS exact isolated H188A configuration')
    print('PASS five feed pins and 22 links')
    return digest(cfg)

def verify_drivers(dst):
    checkpatches(dst/P)
    for path,(_,expected) in DRIVERS.items():
        need(digest(dst/K/'linux-6.18.52'/path)==expected,path)
    need(digest(dst/K/'image-en751627_zte_h188a-v2.dtb')==DT,'DTB hash')
    print('PASS prepared drivers and DTB')

def build(dst,jobs,expected_cfg):
    work=dst.parent
    make=['make','-j'+str(jobs),'V=s','REVISION='+REV,'SOURCE_DATE_EPOCH='+EPOCH]
    run(dst,*make,log=work/'common.log')
    verify_drivers(dst)
    root=dst/TARGET/'root-econet'
    need(digest(root/'etc/ssl/certs/ca-certificates.crt')==
         '5a88c31547f4676417351019576c7e8eaf8f724ff21105a9ee586ffa83866c88','CA bundle')
    name='H188A-V2-v0.2-'
    stage=work/'unverified'
    stage.mkdir()
    tar=stage/(name+'rootfs.tar.gz')
    run(dst,sys.executable,H/'make-rootfs.py',root,tar,'--epoch','0')
    cfg=dst/'.config'
    common=cfg.read_text()
    token='CONFIG_EXTERNAL_CPIO=""'
    need(digest(cfg)==expected_cfg and common.count(token)==1,'Common build configuration drift')
    for mode in ('usb','ram'):
        archive=work/(mode+'.cpio')
        run(dst,sys.executable,H/('make-'+mode+'.py'),tar,archive)
        if mode=='usb':
            need(digest(archive)=='a3300f5e11e3617e10336e21b48686683e3e0e0f2d6cfa298e28d127573f70aa','USB bootstrap drift')
        wanted=common.replace(token,'CONFIG_EXTERNAL_CPIO="'+str(archive)+'"')
        cfg.write_text(wanted)
        run(dst,*make,log=work/(mode+'.log'))
        need(cfg.read_text()==wanted,'Variant config drift')
        verify_drivers(dst)
        v=(dst/K/'vmlinux-initramfs').read_bytes()
        need(archive.read_bytes() in v and b'zte,private-match' not in v,'Embedded archive')
        for marker in [b'NAND-RO-01 denied opcode',b'FACTORY-07 result=%d stopping before MTD',
                       b'FACTORY-09 GMAC0 label result=',b'FACTORY-07 live EEPROMs']:
            need(marker in v,marker)
        need((b'H188A_USBROOT_' in v)==(mode=='usb'),'Variant marker')
        image=(dst/OUT/'openwrt-econet-en751627-zte_h188a-v2-initramfs-kernel.bin').read_bytes()
        need(image==(dst/K/'vmlinuz.bin-initramfs').read_bytes()+
             (dst/K/'image-en751627_zte_h188a-v2.dtb').read_bytes(),'Kernel assembly')
        (stage/(name+mode.upper()+'.bin')).write_bytes(image)
        print(mode,len(image),'bytes, hex length',format(len(image),'X'))
    manifest=''.join(digest(p)+'  '+p.name+'\n' for p in sorted(stage.iterdir()))
    (stage/'SHA256SUMS').write_text(manifest)
    run(stage,'sha256sum','-c','SHA256SUMS')
    stage.rename(work/'candidates')
    print('Built candidates only. Hardware validation and privacy review pending.')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['check','stage','configure','build'])
    parser.add_argument('--work',type=Path,help='New directory outside the input checkout')
    parser.add_argument('--feeds',type=Path,help='Local pinned feed repositories')
    parser.add_argument('--downloads',type=Path,help='Copy a trusted download cache for build mode')
    parser.add_argument('-j',type=int,default=4)
    args=parser.parse_args()
    src=Path.cwd()
    need(os.geteuid()!=0 and args.j>0,'Use a regular account and positive jobs')
    need((src/'include/kernel.mk').is_file(),'Run from the OpenWrt root')
    for k in ('TOPDIR','MAKEFLAGS','GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE','SOURCE_DATE_EPOCH','REVISION'):
        os.environ.pop(k,None)
    os.environ['LC_ALL']='C'
    if args.mode=='check':
        need(args.feeds and not args.work,'Check requires --feeds and creates a temporary directory')
        temp=tempfile.TemporaryDirectory(prefix='h188a-check-')
        work=Path(temp.name).resolve()
    else:
        need(args.work,'Supply --work with a new directory')
        work=args.work.resolve()
        need(src not in work.parents and work!=src,'Choose a separate directory')
        work.mkdir(mode=0o700)
    need(src not in work.parents and not re.search(r'\s',str(work)),'Use a path outside the tree without spaces')
    dst=work/'openwrt'
    print('Workspace',work,flush=True)
    snapshot(src,dst)
    if args.mode=='stage':
        print('Review staged source only:',dst)
        return
    isolate(dst)
    expected_cfg=configure(dst,args.feeds.resolve(strict=True) if args.feeds else None)
    if args.mode=='build':
        if args.downloads:
            cache=args.downloads.resolve(strict=True)
            need(cache not in work.parents and cache!=work,'Invalid cache')
            shutil.copytree(cache,dst/'dl',dirs_exist_ok=True)
        build(dst,args.j,expected_cfg)
    elif args.mode=='check':
        temp.cleanup()
        print('PASS temporary check complete. No kernel build or device access.')

if __name__=='__main__':
    main()

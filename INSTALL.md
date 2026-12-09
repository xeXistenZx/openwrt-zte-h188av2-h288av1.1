# Running OpenWrt from RAM

[العربية](INSTALL.ar.md) | [Home](README.md)

## Compatibility

Tested on two WE Egypt ZTE H188A V2 routers with:

    EN751627 at Wed Jul 29 18:29:54 CST 2020
    version 1.1 free bootbase

Other bootloader builds and H288A compatibility
remain unverified.

## Requirements

- Compatible H188A V2 router.
- Suitable TTL UART adapter.
- Serial terminal with XMODEM support.
- Authorized access to the bootloader console.

Serial settings: 115200 baud, 8N1.

## Downloads

Download the files from the
[v0.1 release](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/releases/tag/v0.1).

| File | Purpose |
|---|---|
| h188a-ram02-read-dump-jump.bin | Experimental RAM modification |
| h188a-ram03-return.bin | Minimal execution-and-return test |
| openwrt-econet-en751627-zte_h188a-v2-initramfs-kernel.bin | OpenWrt RAM image |
| SHA256SUMS | File integrity verification |

Verify the downloaded files:

    sha256sum -c SHA256SUMS

## Bootloader research

Read [our bootloader investigation](BOOTLOADER.md)
to understand the experimental RAM-boot approach
and its compatibility limitations.

The bootloader's XMODEM receiver may report
"received error" despite successful transfer.
This message alone does not establish whether
a transfer succeeded or failed.

## Expected result

A successful boot reaches the OpenWrt console:

    root@OpenWrt:~#

Ethernet and Wi-Fi are not enabled in v0.1.

## Returning to stock

Power-cycle the router and allow normal boot.

This experimental image is not intended for
permanent installation.

Do not flash the initramfs to NAND or use sysupgrade.

## Successful boot example

![OpenWrt running on H188A V2](images/H188a_openwrt_test.webp)

The released initramfs is 5,634,854 bytes.

XMODEM-128 was used in the successful hardware tests.

The experimental return-test binary is not a
firmware image and does not write a memory marker.

Always verify compatibility and file integrity
before experimenting with the release.

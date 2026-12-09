# OpenWrt for ZTE ZXHN H188A V2 / H288A V1.1

[العربية](README.ar.md)

Reviving old routers, reducing electronic waste and giving users freedom.

Our goal is to repurpose Egyptian ISP routers, including their use with FTTH through an external ONT.

## v0.1 — Experimental RAM boot

Successfully tested on two WE H188A V2 routers manufactured in December 2020 and March 2021.

Hardware:
- EcoNet EN751627
- MIPS 1004Kc, four CPU threads
- 128 MB DDR3 RAM
- 128 MB SPI NAND
- Four Ethernet ports

Working:
- OpenWrt with Linux 6.18.52
- RAM boot and UART console
- USB controller detection

Not yet supported:
- Ethernet and Wi-Fi
- Permanent NAND installation
- H288A compatibility remains unverified

## Documentation

- [RAM boot](INSTALL.md)
- [Bootloader discoveries](BOOTLOADER.md)
- [Building from source](BUILD.md)

## Roadmap

- v0.2: Ethernet support
- Future: Wi-Fi, USB root filesystem, performance and permanent installation
- Support for other Egyptian ISP variants

Community contributions are welcome.

This is an independent experimental project.

## Downloads

[v0.1 experimental release](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/releases/tag/v0.1)

The release includes the first tested OpenWrt
initramfs, experimental bootloader research files
and SHA-256 checksums.

[Complete OpenWrt source](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/tree/source-v0.1)

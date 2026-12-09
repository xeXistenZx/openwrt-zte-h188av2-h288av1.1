# OpenWrt for ZTE H188A V2 / H288A V1.1

[العربية](README.ar.md)

## Our mission

Reviving old routers, reducing electronic waste and giving users freedom.

This project focuses on repurposing routers distributed by Egyptian ISPs, helping users reuse their existing equipment with FTTH connections instead of buying new routers.

## Current release: v0.1

Experimental RAM-only OpenWrt based on Linux 6.18.52.

Successfully tested on two WE (Telecom Egypt) H188A V2 units manufactured in December 2020 and March 2021.

### Working
- RAM boot using the stock bootloader.
- 128 MB DDR3 RAM and four CPU threads.
- OpenWrt userspace and UART console.
- USB controller detection.

### Not yet supported
- Ethernet and Wi-Fi.
- Permanent installation to NAND.
- H288A V1.1 compatibility is not yet verified.

## Documentation

- [RAM boot instructions](docs/h188a/en/installation.md)
- [Building from source](docs/h188a/en/build.md)
- [Bootloader research](docs/h188a/en/bootloader-analysis.md)
- [Hardware and compatibility](docs/h188a/en/hardware.md)

## Development

- v0.1: RAM-only OpenWrt boot.
- v0.2: Ethernet support.
- Future: Wi-Fi, USB root filesystem, performance improvements and safe permanent installation.

Community contributions and testing of other ISP variants are welcome.

This is an independent experimental project, not an official OpenWrt release.

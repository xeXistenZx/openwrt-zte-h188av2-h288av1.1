# OpenWrt for ZTE ZXHN H188A V2

[العربية](README.ar.md) · [Boot guide](INSTALL.md) · [Source and builds](openwrt/README.md)

Reuse an Egyptian ISP router with an Ethernet uplink, including an external fibre ONT. This independent experimental project aims to reduce electronic waste and give owners more control over their hardware.

![WE ZTE ZXHN H188A V2](images/h188a_front.webp)

*Illustration based on the December 2020 WE test unit.*

## v0.2 · Choose an edition

Both editions require a serial connection and a fresh kernel transfer after every restart. The stock firmware remains on internal NAND. **Never upload these files to a firmware upgrade page or sysupgrade.**

| Edition | Files to download | After a restart |
|---|---|---|
| RAM | `H188A-V2-v0.2-RAM.bin` | Settings reset. No USB drive needed. |
| USB | `H188A-V2-v0.2-USB.bin` and `H188A-V2-v0.2-rootfs.tar.gz` | Settings stay on the ext4 USB drive. |

Downloads · [v0.2](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/releases/tag/v0.2) · [SHA256SUMS](openwrt/v0.2/SHA256SUMS) · [v0.1](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/releases/tag/v0.1)

## What works

- Three LAN ports and one Ethernet WAN, DHCP, DNS, IPv4 routing and NAT.
- 2.4 GHz and 5 GHz Wi-Fi, LuCI and USB storage.
- Linux 6.18.52 on EcoNet EN751627 with 128 MB DDR3 and four CPU threads.

![LuCI · H188A V2 · USB](images/v02_luci_overview.webp)

*USB edition during testing. Set a root password before connecting clients.*

## Known limitations

The 5 GHz radio can use a random MAC address. DSL and permanent NAND installation are unsupported. H288A V1.1 and other ISP variants remain unverified. Check the exact model before testing.

[Hardware tests](TESTING.md) · [Bootloader research](BOOTLOADER.md) · [Roadmap](ROADMAP.md) · [Changes](CHANGELOG.md)

## Licence and contributions


This is an open-source community project.

Our original contributions are licensed under
GPL-2.0-only, unless otherwise specified.
Existing third-party licences remain applicable.

Everyone is welcome to use, study, reproduce,
modify and improve our work.

We encourage everyone to share their discoveries
and improvements openly for the benefit of the
wider community.

Let's bring new life to old hardware together.

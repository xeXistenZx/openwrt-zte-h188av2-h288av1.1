# ZTE H188A V2 — Bootloader research

[Home](README.md) | [RAM boot](INSTALL.md)

## 1. Tested hardware and bootloader

Two WE Egypt ZTE ZXHN H188A V2 devices,
manufactured in December 2020 and March 2021.

Both reported the following bootloader banner:

    EN751627 at Wed Jul 29 18:29:54 CST 2020
    version 1.1 free bootbase

Hardware:
- EcoNet EN751627
- Big-endian MIPS architecture
- 128 MiB DDR3 RAM
- 128 MiB SPI NAND

## 2. Original limitations

The original CSPBOOT command interface exposes
only a limited selection of commands.

The objective was to establish a temporary OpenWrt
development environment without replacing the
original bootloader or programming NAND.

## 3. Bootloader investigation

The original bootloader was extracted and its
compressed second stage was analysed using MIPS
disassembly.

Our investigation identified:

- Stage 2 runtime memory layout.
- Command names and command-table structures.
- Internal memory-handling functions.
- UART transmission and reception functions.
- An undocumented XMODEM receiver.

Obtaining the original bootloader may require different
methods depending on the device and firmware version.
This research focuses on the analysis of the extracted
bootloader and its capabilities.

## 4. XMODEM findings

The bootloader contains an XMODEM receive
implementation that is not advertised by its
normal help menu.

Our hardware experiments confirmed that data
can be transferred from a computer into RAM.

The bootloader can sometimes report "received error"
even when transferred data is present in memory.
The message alone is therefore not a reliable
indicator of transfer integrity.

Further static analysis identified:

- Standard 128-byte XMODEM packets.
- Support for 1024-byte packets.
- CRC-16 with polynomial 0x1021.
- Legacy 8-bit checksum validation.
- Packet sequence checking.
- Duplicate packet handling.
- UART reception timeouts.
- Retransmission handling.

XMODEM-128 has been verified on physical hardware.
XMODEM-1K remains to be tested.

The implementation examined is receive-only.
A native XMODEM sender has not been identified.

## 5. Temporary bootloader research

Our investigation established that useful internal
functions remained present despite the restricted
command interface.

A temporary RAM modification was evaluated during
development, allowing further investigation and
successful experimental OpenWrt booting.

The original bootloader was not permanently replaced.

The release contains the experimental research
artifacts and the first successfully booted OpenWrt
initramfs image.

## 6. Experimental validation

Successful OpenWrt RAM boot was demonstrated on
both tested H188A V2 devices.

Confirmed:
- UART console.
- Linux 6.18.52 boot.
- Four logical CPU threads.
- OpenWrt userspace.
- USB controller detection.

Ethernet, Wi-Fi and permanent installation remain
outside the scope of v0.1.

## 7. Compatibility with other variants

The project welcomes research on other ISP variants
and the related H288A V1.1.

Bootloader version strings alone are insufficient
to establish binary compatibility.

Different builds may have different runtime
layouts and internal implementations.

H288A compatibility has not yet been established.

## 8. Outstanding research

- Verify XMODEM-1K on hardware.
- Investigate native serial download capabilities.
- Establish reliable read-only NAND backup.
- Investigate stock firmware recovery.
- Compare other ISP bootloader variants.

Original proprietary bootloader dumps are not
distributed by this project.

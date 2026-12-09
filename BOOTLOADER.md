# Bootloader findings

[Home](README.md)

## Tested bootloader

EN751627
Wed Jul 29 18:29:54 CST 2020
Version 1.1 free bootbase

Tested on two WE H188A V2 devices.

## Findings

| Capability | Status |
|---|---|
| XMODEM upload to RAM | Hardware verified |
| RAM inspection | Hardware verified |
| Temporary RAM modification | Hardware verified |
| OpenWrt RAM boot | Hardware verified |
| XMODEM-128 | Hardware verified |
| XMODEM-1K | Identified in disassembly |
| CRC-16 and checksum validation | Identified in disassembly |
| Native XMODEM download | Not established |
| Permanent NAND installation | Not tested |

The stock bootloader contains a restricted command interface.
Static analysis identified additional memory-handling functions.

The existing XMODEM implementation is receive-only.
No native XMODEM sender has been identified.

Different bootloader builds may have incompatible memory layouts.
H288A compatibility remains unverified.

Proprietary bootloader dumps are not distributed.

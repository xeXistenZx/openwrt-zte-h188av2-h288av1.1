# Bootloader research

[العربية](../ar/bootloader-analysis.md) | [Home](../../../README.md)

## Our discovery

The stock CSPBOOT bootloader has a restricted command interface.

Analysis of the decompressed Stage 2 binary showed that
memory inspection and execution functions were still
present, although their original commands were unavailable.

We also discovered that XMODEM could transfer data into RAM,
despite sometimes reporting "received error".

## Research methodology

1. Obtain a bootloader backup from your own device.
2. Extract and decompress Stage 2.
3. Identify its runtime load address.
4. Examine command strings and their associated table entries.
5. Analyse the existing handler functions.
6. Compare the results against the documented bootloader version.

Our verified Stage 2 runtime base is 0x83FB0000.

The experimental patch modifies three command-table entries
in volatile RAM rather than replacing the bootloader.

## Compatibility

The patch was tested on two WE H188A V2 devices with
the July 29, 2020 bootloader.

Different bootloader builds may have different memory layouts.
A matching compilation date alone does not guarantee compatibility.

The original bootloader fingerprints and research findings
are available in research/bootloader/.

The complete extraction and decompression procedure
remains to be documented.

## Safety

No permanent NAND modification is intended.
An incompatible patch may cause unexpected behaviour.

Do not blindly reuse patches on other bootloader versions.

Proprietary bootloader dumps are not distributed.

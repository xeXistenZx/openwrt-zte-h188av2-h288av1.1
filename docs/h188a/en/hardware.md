# Hardware and compatibility

[العربية](../ar/hardware.md) | [Home](../../../README.md)

| Component | Specification |
|---|---|
| Model | ZTE ZXHN H188A V2 |
| SoC | EcoNet EN751627 |
| CPU | MIPS 1004Kc, 4 threads |
| RAM | 128 MB DDR3 |
| Flash | 128 MB SPI NAND |
| Ethernet | 4 RJ45 ports |
| UART | 115200, 8N1 |

## Tested devices

- WE Egypt, December 2020.
- WE Egypt, March 2021.

Both report the same bootloader build:
29 July 2020, version 1.1 free bootbase.

H288A V1.1 and other ISP variants remain development targets.

## UART connection

Use a compatible TTL serial adapter.
Connect GND and cross TX/RX.
Do not connect VCC.

Verify the pinout and logic voltage before connecting.

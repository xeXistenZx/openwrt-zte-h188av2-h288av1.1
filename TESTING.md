# H188A V2 · v0.2 hardware tests

[Home](README.md) · [العربية](TESTING.ar.md)

Both editions booted. The tester confirmed LuCI and internet access over Ethernet and both wireless bands. On the second USB boot the saved configuration survived. The USB root mounted read-write on ext4. The observed MTD inventory was empty and the factory reader reported stopping before registration.

| Internet speed test | RAM | USB |
|---|---:|---|
| Ethernet | 121 Mbps | Similar, no separate number recorded |
| 2.4 GHz | 46 Mbps | Similar |
| 5 GHz | 182 Mbps | Similar |

These are individual internet tests. Local network limits remain unmeasured. Available memory with Wi-Fi was about 19.2 MiB on RAM and 27.3 MiB on USB at different uptimes. The two WE devices manufactured in December 2020 and March 2021 were both tested for v0.1. The v0.2 results do not establish coverage of both units.

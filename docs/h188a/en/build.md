# Build v0.2

Use Linux with the standard OpenWrt build dependencies, Git, Python 3 and internet access. Run as a regular user. Choose a fresh work path without spaces outside the checkout. Allow ample storage and check per-user quotas. A shared 16 GiB tmpfs hit a quota during testing.


```sh
git clone --single-branch -b source-v0.2 https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1.git h188a-source
cd h188a-source
python3 scripts/h188a/build.py build --work "$HOME/h188a-v02-build" -j 2
cd "$HOME/h188a-v02-build/candidates"
sha256sum -c SHA256SUMS
```

The helper selects five pinned feeds and 22 package links. It activates the H188A profile and two restricted NAND patches in a temporary copy and builds both variants. With local pinned feed repositories, run `python3 scripts/h188a/build.py check --feeds /path/to/feeds` from the source root to validate configuration only.

[Complete source](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/tree/source-v0.2) · [Published checksums](https://github.com/xeXistenZx/openwrt-zte-h188av2-h288av1.1/blob/main/openwrt/v0.2/SHA256SUMS)

The seed configuration and DTS here are for reference. The complete source includes the necessary scripts. A fresh build can produce different keys, package metadata and paths. Compare your build against its own manifest. Binary reproducibility remains unproven.

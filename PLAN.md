# OpenWrt Port Plan: Qualcomm IPQ40xx / AP-DK01.1-C2

## Background
- Forum requests for OpenWrt support (2018, 2021).
- SoC: Qualcomm IPQ40xx (machine model IPQ40xx/AP-DK01.1-C2), quad-core ARMv7 Cortex-A7.
- Supported family under OpenWrt `ipq40xx` target.
- Historical support for AP-DK01.1-C1 existed but was removed (PR #13270) due to outdated non-standard DT patches and lack of DSA conversion. C2 variant differs primarily by SPI-NAND presence.
- Upstream kernel has historical DTS for qcom-ipq4019-ap.dk01.1-c2.dts (SPI NAND on BLSP1 SPI CS1).

## Goals
- Modernize and re-introduce board support for AP-DK01.1-C2 using current OpenWrt kernel (6.x), proper device tree, DSA for Ethernet (QCA8075), and standard board.d scripts.
- Produce bootable images (FIT / sysupgrade).
- Document installation (likely via U-Boot TFTP + SPI/NAND write).

## Tasks

### Phase 1: Research & Reference Collection [x]
- [x] Collect historical DTS patches for DK01.1 (C1 and C2) from OpenWrt git history and upstream.
- [x] Identify flash layout: SPI NOR partitions (SBL1, MIBIB, QSEE, CDT, DDRPARAMS, APPSBLENV, APPSBL, ART, etc.) + SPI NAND.
- [x] Note WiFi caldata extraction (ART partition offsets for ath10k).
- [x] Confirm Ethernet: QCA8075, PSGMII, EDMA.
- [x] Check USB, LEDs, buttons if present.
- [x] Review current ipq40xx device examples (e.g., similar reference or commercial boards).

### Phase 2: Device Tree & Kernel Support [x]
- [x] Create modern `qcom-ipq4019-ap.dk01.1-c2.dts` based on current qcom-ipq4019.dtsi + historical additions (TCSR, ethernet enables, SPI NAND). (skeleton in dts/)
- [x] Define partitions for SPI NOR and SPI NAND. (complete: standard Qualcomm boot chain + ART nvmem + firmware/ubi placeholders)
- [x] Enable MDIO, ESS switch, EDMA, USB as needed.
- [x] Set compatible = "qcom,ap-dk01.1-c2", "qcom,ipq4019".
- [x] Memory size (historically 256MB).
- [x] Add to OpenWrt `target/linux/ipq40xx/dts/` or files/. (prepared under openwrt/target/linux/ipq40xx/dts/qcom/ for integration; includes TCSR nodes)

### Phase 3: Image & Board Integration [ ]
- [ ] Add `Device/qcom_ap-dk01.1-c2` in `target/linux/ipq40xx/image/generic.mk`.
  - SOC := qcom-ipq4019
  - DEVICE_DTS := qcom-ipq4019-ap.dk01.1-c2
  - KERNEL_SIZE, IMAGE_SIZE based on flash (adjust for NAND).
  - Use FitImage or UbiFit as appropriate.
  - DEVICE_PACKAGES: ath10k-firmware-qca4019, etc.
- [ ] Update `base-files/etc/board.d/02_network` for lan/wan (typically eth0/eth1 with switch).
- [ ] Add caldata extraction in `etc/hotplug.d/firmware/11-ath10k-caldata`.
- [ ] Board detection in board.d or elsewhere.

### Phase 4: Build & Validation [ ]
- [ ] Set up OpenWrt build environment (or CI).
- [ ] Select target, enable the new device, build image.
- [ ] Validate: image generates successfully, DTS compiles, no obvious errors.
- [x] (Optional) Unit tests: DTS schema checks, image checksums, script syntax. (basic DTS content checks in scripts/validate_dts.py)

### Phase 5: Testing & Documentation [ ]
- [ ] Hardware test if available: boot, ethernet, WiFi, flash.
- [ ] Write INSTALL.md with U-Boot commands.
- [ ] Update README with status.

### Phase 6: Upstream Contribution [ ]
- [ ] Prepare patches for openwrt/openwrt.
- [ ] Address review (DSA, DT style, etc.).

## Notes
- Start with C1-like SPI NOR support and extend for C2 SPI-NAND.
- Prefer upstream-compatible DT syntax.
- Mark tasks complete in this file as work progresses and commit.
- Research summary: see docs/RESEARCH.md
- DTS: see dts/qcom-ipq4019-ap.dk01.1-c2.dts (and OpenWrt-ready copy under openwrt/target/linux/ipq40xx/dts/qcom/)
- Unit test: scripts/validate_dts.py

## References
- OpenWrt PR #13270 (removal)
- Historical commits for ap-dk01.1-c1
- Upstream: qcom-ipq4019-ap.dk01.1-c2.dts
- OpenWrt ipq40xx target

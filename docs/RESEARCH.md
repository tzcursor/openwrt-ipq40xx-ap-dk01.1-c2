# Research Notes: AP-DK01.1-C2

## Hardware Summary (from historical sources)
- SoC: Qualcomm IPQ4019 / IPQ40xx family (quad-core Cortex-A7 @ ~717 MHz)
- RAM: 256 MB (reg = <0x80000000 0x10000000>)
- Flash:
  - SPI NOR (C1 typical): MX25L25635F or similar, partitions include SBL1, MIBIB, QSEE, CDT, DDRPARAMS, APPSBLENV, APPSBL, ART
  - C2 specific: SPI NAND (mt29f) on BLSP1 SPI CS1 (gpio 59), alongside possible NOR on CS0
- Ethernet: QCA8075 multiport PHY (WAN + 4x LAN), PSGMII interface, EDMA
- WiFi: Dual ath10k (QCA4019), pre-cal from ART partition (offsets typically 0x1000 / 0x5000)
- USB: Host mode (TCSR config)
- Model string: "Qualcomm Technologies, Inc. IPQ40xx/AP-DK01.1-C2"

## Historical OpenWrt Support
- Added for C1 around 2017 (ipq806x then ipq40xx).
- Support carried via patches for TCSR, ethernet enables, partitions.
- Removed in PR #13270 because:
  - Patches contained non-standard / invalid DT syntax.
  - Never converted to DSA.
  - Reference boards scarce.

## Upstream Kernel DTS (historical)
```dts
// qcom-ipq4019-ap.dk01.1-c2.dts
#include "qcom-ipq4019-ap.dk01.1.dtsi"
/ {
	model = "Qualcomm Technologies, Inc. IPQ40xx/AP-DK01.1-C2";
	soc {
		spi_0: spi@78b5000 {
			status = "ok";
			cs-gpios = <&tlmm 54 0>, <&tlmm 59 0>;
			num-cs = <2>;
			mt29f@1 {
				compatible = "spinand,mt29f";
				reg = <1>;
				spi-max-frequency = <24000000>;
			};
		};
	};
};
```

## Key Enablements from Old Patches
- TCSR nodes for USB host, ESS PSGMII, WiFi GLB/NOC.
- status = "okay" on mdio, ess-switch, ess-psgmii, edma, USB phys/controllers.
- SPI flash partitions on &blsp1_spi1.

## Next Steps from Research
- Reconstruct clean DT using current OpenWrt qcom-ipq4019.dtsi as base.
- Map partitions accurately (need OEM dump or more logs if possible).
- Follow modern ipq40xx device patterns for DSA switch config.

## References
- OpenWrt git history for target/linux/ipq40xx/patches-*/900-dts-ipq4019-ap-dk01.1.patch
- Upstream mailing list: [PATCH] ARM: dts: ipq4019: Add ipq4019-ap-dk01-c2 board file
- Removal: https://github.com/openwrt/openwrt/pull/13270

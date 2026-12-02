#!/usr/bin/env python3
"""Basic validation for the AP-DK01.1-C2 DTS skeleton.
Checks for required nodes and properties. Not a full dtc compile.
"""
import re
import sys
from pathlib import Path

def validate(dts_path: Path) -> bool:
    content = dts_path.read_text()
    checks = [
        (r'model = "Qualcomm Technologies, Inc\. IPQ40xx/AP-DK01\.1-C2"', "model string"),
        (r'compatible = "qcom,ap-dk01\.1-c2", "qcom,ipq4019"', "compatible"),
        (r'reg = <0x80000000 0x10000000>', "memory size"),
        (r'&mdio', "mdio enable"),
        (r'&ess_switch', "ess switch"),
        (r'&edma', "edma"),
        (r'spi-nand@1', "SPI NAND"),
        (r'label = "ART"', "ART partition"),
        (r'&wifi0', "wifi0"),
    ]
    ok = True
    for pattern, name in checks:
        if not re.search(pattern, content):
            print(f"FAIL: missing {name}")
            ok = False
        else:
            print(f"OK: {name}")
    return ok

if __name__ == "__main__":
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "dts/qcom-ipq4019-ap.dk01.1-c2.dts")
    if not path.exists():
        print(f"File not found: {path}")
        sys.exit(1)
    success = validate(path)
    sys.exit(0 if success else 1)

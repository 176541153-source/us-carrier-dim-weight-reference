#!/usr/bin/env python3
"""Compare UPS, FedEx, and USPS dimensional and billable weight for a US parcel."""
import math
import sys

def main() -> int:
    if len(sys.argv) != 5:
        print("Usage: python3 compare_dim_weight.py <L_in> <W_in> <H_in> <actual_lb>")
        return 2
    L, W, H, actual = map(float, sys.argv[1:5])
    cubic_in = L * W * H
    actual_billed = math.ceil(actual)

    carriers = [
        ("UPS (139 divisor)", 139, 0),
        ("FedEx (139 divisor)", 139, 0),
        ("USPS (166 divisor, >1728 in^3)", 166, 1728),
    ]
    print(f"Box: {L:g} x {W:g} x {H:g} in ({cubic_in:.0f} in^3) | Scale weight: {actual:g} lb
")
    for name, div, threshold in carriers:
        if cubic_in > threshold:
            dim_wt = math.ceil(cubic_in / div)
        else:
            dim_wt = 0
        billable = max(actual_billed, dim_wt)
        driver = "DIM" if dim_wt > actual_billed else "Actual"
        print(f"- {name:32s} | DIM: {dim_wt:2d} lb | Billable: {billable:2d} lb ({driver})")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

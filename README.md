# US Carrier Dimensional Weight Reference (UPS, FedEx & USPS)

Quick reference tables and a zero-dependency Python CLI tool for comparing **dimensional weight (DIM weight)** and **billable weight** across US parcel carriers before buying shipping labels or auditing carrier invoices.

For an interactive side-by-side browser calculator (inches or centimeters) and local invoice CSV discrepancy auditing, use **[Parcel Ledger](https://parcelledger.top/)**.

## Standard US Domestic DIM Weight Formula

```text
Dimensional Weight (lb) = ceil((Length × Width × Height) / Carrier Divisor)
Billable Weight (lb)    = max(ceil(Actual Scale Weight), Dimensional Weight)
```

| Carrier | Typical Retail / Published Divisor (in³/lb) | Threshold / Notes |
|---|---:|---|
| **UPS (Retail / Daily)** | `139` | Applies to most domestic Ground & Air packages; negotiated commercial contracts often use `139` or `166`. |
| **FedEx (Retail / Standard)** | `139` | Applies across FedEx Ground, Home Delivery, and Express; custom divisors may apply under contract. |
| **USPS (Ground Advantage / Priority)** | `166` | Applies when box volume exceeds **1 cubic foot (1,728 in³)**. |

## Quick CLI Comparison

Compare a 16 × 12 × 10 inch box weighing 4.5 lb across UPS, FedEx, and USPS:

```bash
python3 compare_dim_weight.py 16 12 10 4.5
```

## Common Invoice Audit Triggers

- **Outer vs. inner carton dimensions**: Carriers laser-scan the *outer* box dimensions (including bulged tape flaps), not the nominal inner box size printed on the cardboard.
- **Rounding up fractions**: Even `12.1"` can round up to `13"` depending on carrier measurement rules, pushing a carton across a higher weight tier.
- **USPS 1,728 in³ cliff**: Shaving 1 inch off a single side can drop a package under 1 cubic foot and eliminate USPS DIM weight completely.

## Browser Tool

- **[Parcel Ledger — Dimensional Weight Calculator & Invoice Auditor](https://parcelledger.top/)** — Compare UPS, FedEx, and USPS billable weights side by side and audit shipping invoice CSVs in your browser.

## License

MIT

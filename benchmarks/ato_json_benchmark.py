#!/usr/bin/env python3
"""Reproducible ATO JSON size and round-trip benchmark (Python standard library only).

Run:
    python benchmarks/ato_json_benchmark.py

This benchmark measures UTF-8 payload bytes and semantic round-trip integrity.
It does NOT measure model tokens, latency, or model quality.
"""
from __future__ import annotations

import json

LONG_TO_SHORT = {
    "transaction_id": "id",
    "supplier_name": "sup",
    "origin_country": "orig",
    "customs_value_usd": "cv",
    "freight_cost_usd": "fr",
    "insurance_cost_usd": "ins",
    "vat_rate": "vat",
    "hs_code": "hs",
    "currency": "ccy",
    "description": "desc",
}
SHORT_TO_LONG = {short: long for long, short in LONG_TO_SHORT.items()}


def make_records(count: int) -> list[dict]:
    records = []
    countries = ("BY", "KZ", "CN", "DE", "PL")
    vat_rates = (0.12, 0.16, 0.20)
    for i in range(1, count + 1):
        records.append(
            {
                "transaction_id": f"TR-2026-{i:05d}",
                "supplier_name": f"Industrial Supplier {((i - 1) % 12) + 1:02d}",
                "origin_country": countries[i % len(countries)],
                "customs_value_usd": round(12500.0 + i * 137.25, 2),
                "freight_cost_usd": round(420.0 + i * 3.75, 2),
                "insurance_cost_usd": round(65.0 + i * 0.42, 2),
                "vat_rate": vat_rates[i % len(vat_rates)],
                "hs_code": f"{840000 + (i % 100):06d}",
                "currency": "USD",
                "description": f"Industrial components batch {i:03d}",
            }
        )
    return records


def encode(data, *, minified: bool) -> bytes:
    if minified:
        text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    else:
        text = json.dumps(data, ensure_ascii=False)
    return text.encode("utf-8")


def abbreviate(record: dict) -> dict:
    return {LONG_TO_SHORT[key]: value for key, value in record.items()}


def expand(record: dict) -> dict:
    return {SHORT_TO_LONG[key]: value for key, value in record.items()}


def pct_saved(reference: int, candidate: int) -> float:
    return (1 - candidate / reference) * 100


def main() -> None:
    print("| Records | Standard JSON (bytes) | Minified JSON (bytes) | Minified + short keys (bytes) | Whitespace saved | Total saved |")
    print("|---:|---:|---:|---:|---:|---:|")

    for count in (1, 10, 100):
        original = make_records(count)
        standard = encode(original, minified=False)
        minified = encode(original, minified=True)
        abbreviated_data = [abbreviate(row) for row in original]
        abbreviated = encode(abbreviated_data, minified=True)

        assert json.loads(standard) == original
        assert json.loads(minified) == original
        restored = [expand(row) for row in json.loads(abbreviated)]
        assert restored == original

        whitespace_saving = pct_saved(len(standard), len(minified))
        total_saving = pct_saved(len(standard), len(abbreviated))
        print(
            f"| {count} | {len(standard)} | {len(minified)} | {len(abbreviated)} "
            f"| {whitespace_saving:.2f}% | {total_saving:.2f}% |"
        )

    print("\nPASS: all JSON variants parse and abbreviated records round-trip exactly.")


if __name__ == "__main__":
    main()

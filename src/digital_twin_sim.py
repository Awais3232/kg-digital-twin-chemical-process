"""
Knowledge-Graph Digital Twin for Sustainable Chemical Manufacturing
Mass balance, specific energy, and carbon-intensity snapshot calculator.

Author: Muhammad Awais Liaqat
ORCID: https://orcid.org/0009-0007-6283-4376
"""

from dataclasses import dataclass


@dataclass
class TwinSnapshot:
    batch_id: str
    feed_tonnes: float
    product_tonnes: float
    energy_gj: float

    @property
    def yield_ratio(self) -> float:
        return self.product_tonnes / self.feed_tonnes if self.feed_tonnes else 0.0

    @property
    def specific_energy_gj_per_t(self) -> float:
        return self.energy_gj / self.product_tonnes if self.product_tonnes else 0.0

    def carbon_intensity_t_per_t(self, ef_kg_co2e_per_gj: float) -> float:
        total_kg = self.energy_gj * ef_kg_co2e_per_gj
        return (total_kg / 1000.0) / self.product_tonnes if self.product_tonnes else 0.0


if __name__ == "__main__":
    snapshot = TwinSnapshot(
        batch_id="BATCH-2026-01",
        feed_tonnes=120.0,
        product_tonnes=106.8,
        energy_gj=410.0,
    )
    print(
        {
            "batch_id": snapshot.batch_id,
            "yield_ratio": round(snapshot.yield_ratio, 4),
            "specific_energy_gj_per_t": round(snapshot.specific_energy_gj_per_t, 3),
            "co2e_t_per_t_at_56_1": round(snapshot.carbon_intensity_t_per_t(56.1), 4),
        }
    )

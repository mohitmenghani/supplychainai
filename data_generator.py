import os
import numpy as np
import pandas as pd


class SupplyChainDataGenerator:

    def __init__(
        self,
        num_days=730,
        num_skus=50,
        num_warehouses=3,
        num_suppliers=5,
        seed=42,
    ):

        self.num_days = num_days
        self.num_skus = num_skus
        self.num_warehouses = num_warehouses
        self.num_suppliers = num_suppliers

        np.random.seed(seed)

    def generate(self):

        dates = pd.date_range(
            start="2024-01-01",
            periods=self.num_days,
            freq="D",
        )

        records = []

        for sku_idx in range(self.num_skus):

            sku = f"SKU_{sku_idx+1:03d}"

            base_demand = np.random.randint(
                50,
                200,
            )

            unit_price = round(
                np.random.uniform(
                    5,
                    50,
                ),
                2,
            )

            warehouse = (
                f"WH_{np.random.randint(1, self.num_warehouses+1):02d}"
            )

            supplier = (
                f"SUP_{np.random.randint(1, self.num_suppliers+1):02d}"
            )

            inventory = np.random.randint(
                300,
                600,
            )

            for day_idx, date in enumerate(dates):

                weekly_factor = (
                    1
                    + 0.20
                    * np.sin(
                        2
                        * np.pi
                        * day_idx
                        / 7
                    )
                )

                annual_factor = (
                    1
                    + 0.10
                    * np.sin(
                        2
                        * np.pi
                        * day_idx
                        / 365
                    )
                )

                promotion_flag = (
                    np.random.rand() < 0.10
                )

                promotion_multiplier = (
                    1.15
                    if promotion_flag
                    else 1.00
                )

                noise = np.random.normal(
                    0,
                    base_demand * 0.10,
                )

                demand = max(
                    0,
                    int(
                        base_demand
                        * weekly_factor
                        * annual_factor
                        * promotion_multiplier
                        + noise
                    ),
                )

                supplier_disruption = (
                    np.random.rand() < 0.02
                )

                transport_delay = (
                    np.random.randint(1, 4)
                    if np.random.rand() < 0.03
                    else 0
                )

                lead_time = np.random.randint(
                    3,
                    6,
                )

                if supplier_disruption:
                    lead_time += np.random.randint(
                        2,
                        6,
                    )

                inventory = max(
                    0,
                    inventory - demand,
                )

                reorder_point = (
                    base_demand * 3
                )

                if inventory < reorder_point:

                    replenishment = (
                        base_demand * 7
                    )

                    inventory += replenishment

                stockout = (
                    inventory == 0
                )

                records.append(
                    {
                        "date": date,
                        "sku_id": sku,
                        "warehouse_id": warehouse,
                        "supplier_id": supplier,
                        "daily_demand": demand,
                        "inventory_level": inventory,
                        "lead_time_days": lead_time,
                        "unit_price": unit_price,
                        "promotion_flag": int(
                            promotion_flag
                        ),
                        "transport_delay_days": transport_delay,
                        "supplier_disruption": int(
                            supplier_disruption
                        ),
                        "stockout": int(
                            stockout
                        ),
                    }
                )

        df = pd.DataFrame(records)

        os.makedirs(
            "data",
            exist_ok=True,
        )

        output_path = (
            "data/synthetic_supply_chain.csv"
        )

        df.to_csv(
            output_path,
            index=False,
        )

        print(
            f"Synthetic dataset saved to {output_path}"
        )

        print(
            f"Rows generated: {len(df):,}"
        )

        return df
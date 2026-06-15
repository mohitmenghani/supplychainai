import pandas as pd


def create_training_dataset(
    sales_df,
    calendar_df=None,
):

    demand_columns = [
        col
        for col in sales_df.columns
        if col.startswith("d_")
    ]

    training_rows = []

    for _, row in sales_df.iterrows():

        demand_series = (
            row[demand_columns]
            .astype(float)
            .values
        )

        # Need enough history
        for t in range(28, len(demand_series) - 1):

            training_rows.append(
                {
                    "lag_7":
                        demand_series[t - 7],

                    "lag_14":
                        demand_series[t - 14],

                    "lag_28":
                        demand_series[t - 28],

                    "rolling_mean_7":
                        demand_series[
                            t - 7:t
                        ].mean(),

                    "rolling_mean_28":
                        demand_series[
                            t - 28:t
                        ].mean(),

                    "target":
                        demand_series[t],
                }
            )

    dataset = pd.DataFrame(
        training_rows
    )

    dataset.dropna(
        inplace=True
    )

    return dataset
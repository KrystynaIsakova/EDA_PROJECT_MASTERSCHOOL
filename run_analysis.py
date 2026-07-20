from src.config import (
    DATA_PATH,
    FIGURES_DIR,
    REPORTS_DIR,
    TARGET,
)

from src.data_loader import load_data
from src.statistics import (
    dataset_summary,
    descriptive_statistics,
)

from src.preprocessing import (
    missing_values,
    duplicate_rows,
)

from src.visualizations import (
    plot_target_distribution,
    plot_heatmap,
    plot_histogram,
    plot_boxplot,
    plot_categorical,
)

from src.utils import create_output_folders


def main():

    create_output_folders(
        FIGURES_DIR,
        REPORTS_DIR,
    )

    df = load_data(DATA_PATH)

    print(dataset_summary(df))

    print()

    print(missing_values(df))

    print()

    print(descriptive_statistics(df))

    plot_target_distribution(
        df,
        TARGET,
        FIGURES_DIR / "target_distribution.png",
    )

    plot_heatmap(
        df,
        FIGURES_DIR / "correlation_heatmap.png",
    )

    plot_histogram(
        df,
        "Customer_rating",
        FIGURES_DIR / "customer_rating.png",
    )

    plot_boxplot(
        df,
        "Discount_offered",
        FIGURES_DIR / "discount_boxplot.png",
    )

    plot_categorical(
        df,
        "Mode_of_Shipment",
        FIGURES_DIR / "shipment_mode.png",
    )


if __name__ == "__main__":
    main()
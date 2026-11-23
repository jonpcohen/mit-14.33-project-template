"""Generate a synthetic retail panel and every result used by the sample paper.

All inputs are generated here with a fixed seed; no external data are needed.
Replace this example with your project's analysis when adapting the template.
"""

from pathlib import Path
import random
from statistics import mean

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    rng = random.Random(1433)
    rows = []
    for product, base_price in [("Coffee", 8), ("Tea", 5), ("Cocoa", 6)]:
        for store in range(6):
            for week in range(24):
                promotion = rng.random() < 0.25
                price = base_price + rng.uniform(-1, 1) - 1.5 * promotion
                quantity = max(0, 55 - 3 * price + 8 * promotion + rng.gauss(0, 4))
                rows.append((product, store, week, price, quantity, promotion))

    prices = [row[3] for row in rows]
    quantities = [row[4] for row in rows]
    mean_price = mean(prices)
    mean_quantity = mean(quantities)
    slope = sum((x - mean_price) * (y - mean_quantity) for x, y in zip(prices, quantities)) / sum(
        (x - mean_price) ** 2 for x in prices
    )
    intercept = mean_quantity - slope * mean_price

    output = Path(__file__).resolve().parents[1] / "output"
    output.mkdir(exist_ok=True)
    # Overwrite every result the paper uses on every successful run.
    for name, value in {
        "n-observations": f"{len(rows):,}",
        "mean-price": f"{mean_price:.2f}",
        "price-quantity-slope": f"{slope:.2f}",
    }.items():
        (output / f"{name}.txt").write_text(value, encoding="utf-8")

    table = [
        r"\begin{tabular}{lrrr}",
        r"\toprule",
        r"Product & Mean price (\$) & Mean quantity & Promotion rate \\",
        r"\midrule",
    ]
    for product in ["Coffee", "Tea", "Cocoa"]:
        group = [row for row in rows if row[0] == product]
        table.append(
            f"{product} & {mean(row[3] for row in group):.2f} & "
            f"{mean(row[4] for row in group):.2f} & {mean(row[5] for row in group):.2f} "
            + r"\\"
        )
    table.extend([r"\bottomrule", r"\end{tabular}"])
    (output / "results-by-product.tex").write_text("\n".join(table) + "\n", encoding="utf-8")

    # The appendix counts observations from the same sample as the regression.
    n_promoted = sum(row[5] for row in rows)
    promotion_table = [
        r"\begin{tabular}{lr}",
        r"\toprule",
        r"Promotion status & Observations \\",
        r"\midrule",
        f"Promotion & {n_promoted:,} " + r"\\",
        f"No promotion & {len(rows) - n_promoted:,} " + r"\\",
        r"\bottomrule",
        r"\end{tabular}",
    ]
    (output / "results-by-promotion.tex").write_text(
        "\n".join(promotion_table) + "\n", encoding="utf-8"
    )

    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.scatter(prices, quantities, alpha=0.35, s=12)
    endpoints = [min(prices), max(prices)]
    ax.plot(endpoints, [intercept + slope * x for x in endpoints], color="black")
    ax.set(xlabel="Posted price ($)", ylabel="Quantity sold (units)")
    fig.tight_layout()
    fig.savefig(output / "price-quantity.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    print(f"Wrote paper outputs to {output}")


if __name__ == "__main__":
    main()

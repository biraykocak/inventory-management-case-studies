# Inventory Management: Decision-Making Through Case Studies

Companion to *Inventory Management: Decision-Making Through Case Studies: 12 Applied Business Cases in Inventory Planning and Optimization*, Biray Koçak.

## About the book

**Inventory Management: Decision-Making Through Case Studies**  
*12 Applied Business Cases in Inventory Planning and Optimization*  
**Author:** Biray Koçak (2026)

This book presents twelve applied business cases that connect inventory management theory with quantitative analysis and managerial decision-making. Designed for university students, instructors, and professionals in logistics, supply chain management, and operations management, it explores practical inventory planning and optimization problems using business scenarios and analytical models.

### Inventory management topics and learning resources

Readers can practice inventory policy evaluation, inventory planning and optimization, cost and service-level trade-offs, and quantitative decision-making. The optional companion materials include Excel inventory management exercises, Python examples, synthetic case datasets, and a miniature inventory portfolio exercise for hands-on learning.

### Available editions on Amazon

- [Paperback — Inventory Management: Decision-Making Through Case Studies](https://www.amazon.com/dp/B0HVMY1B5X)
- [Hardcover — Inventory Management: Decision-Making Through Case Studies](https://www.amazon.com/dp/B0HVN2MVY4)
- [Kindle eBook — Inventory Management: Decision-Making Through Case Studies](https://www.amazon.com/dp/B0HVLYW3LJ)

These are synthetic teaching data, not records of actual firms. All core exercises can be completed from the book without a download. The package contains solutions and is not a secure exam package. No account, registration, paid subscription or proprietary optimizer is required to run the Python examples.

## Getting started

Use GitHub’s Code → Download ZIP option and extract the complete archive before opening files. Open `Inventory_12_Baseline_Labs.xlsx` for the twelve original calculation labs; use `RC5_Additional_Labs.xlsx` for additional exercises in Cases 1, 3, 4, 10 and 12. The supplementary Case 12 exercise uses a stricter 99.8% critical service threshold than the baseline (97%). Enter percentages as percentages or decimal fractions. The larger 150-SKU model is not included in this reader package.

- `data/`: 14 printed exhibit tables and a normalized Case 7 weekly table. Some CSV fields preserve printed display formatting; convert currencies and percentages before numeric analysis.
- `python/`: 15 standalone examples. Run individually with Python 3, e.g. `python python/listing_01.py` (Windows: `py -3 python/listing_01.py`).
- `mini_portfolio/`: editable 10-SKU, eight-week exercise. Run `python mini_portfolio/run_csv.py`; the CSV is located automatically beside the script. Supply another CSV as the first argument to explore changed conditions. Selection uses weeks 1–5 only; weeks 6–8 are holdout. Do not tune the policy on holdout.

## Check your installation

Run `python verify_companion.py` from the extracted folder. This checks file integrity, executes the 15 examples and verifies the miniature portfolio baseline. It does not recalculate Excel or validate the full 150-SKU model.

Baseline miniature model: 1,024 combinations, 618 feasible, one optimum; calibration cost $133.34, average value $546.80, overall fill 99.60%, critical fill 98.78%; holdout critical fill 91.38% (below the 95% target). Differences between calibration and holdout are intentional.

## Distribution terms

See [LICENSE.md](LICENSE.md) for the educational-use permissions and restrictions. These terms become effective upon public release by the author. The paid book and its PDF, EPUB and Kindle editions are not included or licensed by this repository.

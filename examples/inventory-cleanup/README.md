# Inventory cleanup sample

[Before-and-after preview](Inventory-Before-and-After.png) · [Before workbook](Inventory-Before.xlsx) · [Cleaned workbook](Inventory-Cleaned.xlsx)

This example uses synthetic inventory data. The cleaned workbook contains one editable worksheet named **Cleaned**, with filterable headers and all six original columns.

| What the sample shows | Result |
|---|---|
| An exact duplicate for `NB-002` | Kept one row with quantity 15 and unit price 4.75. |
| Product names and SKUs with different case or stray spaces | Matched rows for `WB-001` and `HP-003` and retained one consistent product name for each. |
| SKU `0007` with zero stock | Preserved the leading zeroes, zero quantity, and unit price of 1.90. |
| Input and output row counts | Eight source rows became five unique products. All six columns are present in both workbooks. |

The sample removes duplicates only when the quantity, price, category, bin, and normalized name agree. If two rows for the same SKU disagree, the script stops and names the conflicting SKU. For a live inventory, the buyer would decide which value is authoritative before we merge or remove those rows.

To reproduce the sample, run `python3 examples/inventory-cleanup/build_sample.py` from the repository root with `openpyxl` 3.1.5 installed.

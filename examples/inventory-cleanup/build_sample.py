"""Rebuild the two synthetic inventory workbooks with openpyxl."""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo


HEADERS = ("SKU", "Product name", "Category", "Quantity", "Unit price", "Bin")
RAW = (
    ("WB-001", "Water Bottle", "Drinkware", 24, 12.50, "A-01"),
    (" wb-001 ", " water  bottle", "Drinkware", 24, 12.50, "A-01"),
    ("NB-002", "Grid Notebook", "Stationery", 15, 4.75, "B-04"),
    ("NB-002", "Grid Notebook", "Stationery", 15, 4.75, "B-04"),
    ("HP-003", "Desk Hook", "Hardware", 8, 3.25, "C-02"),
    (" hp-003 ", "DESK HOOK", "Hardware", 8, 3.25, "C-02"),
    (" 0007 ", "Binder Clips", "Stationery", 0, 1.90, "B-08"),
    ("AC-008", "Cable Organizer", "Hardware", 12, 6.40, "C-03"),
)


def display_name(name):
    return " ".join(name.split())


def clean(rows):
    by_sku = {}
    for row_number, (sku, name, *fields) in enumerate(rows, start=2):
        sku = sku.strip().upper()
        if not sku:
            raise ValueError(f"Row {row_number} has no SKU.")

        name = display_name(name)
        if sku not in by_sku:
            by_sku[sku] = (sku, name, *fields)
            continue

        _, existing_name, *existing_fields = by_sku[sku]
        if existing_name.casefold() != name.casefold() or existing_fields != fields:
            raise ValueError(f"Row {row_number} conflicts with an earlier row for {sku}.")

    return tuple(by_sku.values())


def save_workbook(destination, sheet_name, rows):
    book = Workbook()
    sheet = book.active
    sheet.title = sheet_name
    sheet.freeze_panes = "B2"
    sheet.sheet_view.showGridLines = False
    sheet.append(HEADERS)
    for row in rows:
        sheet.append(row)

    for index, width in enumerate((16, 25, 16, 13, 14, 11), start=1):
        sheet.column_dimensions[get_column_letter(index)].width = width

    for cells in sheet.iter_rows(min_row=2):
        cells[0].number_format = "@"
        cells[0].font = Font(name="Consolas", color="172554")
        cells[3].alignment = Alignment(horizontal="right")
        cells[4].number_format = "0.00"

    table = Table(displayName=f"{sheet_name}Inventory", ref=f"A1:F{sheet.max_row}")
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    sheet.add_table(table)
    book.save(destination)


def main():
    folder = Path(__file__).resolve().parent
    cleaned = clean(RAW)
    save_workbook(folder / "Inventory-Before.xlsx", "Before", RAW)
    save_workbook(folder / "Inventory-Cleaned.xlsx", "Cleaned", cleaned)


if __name__ == "__main__":
    main()

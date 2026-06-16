from openpyxl import load_workbook

def excel_to_text(path: str) -> str:
    wb = load_workbook(path, data_only=True)
    parts = []
    for sheet in wb.worksheets:
        for row in sheet.iter_rows(values_only=True):
            row_vals = [str(v) for v in row if v is not None]
            if row_vals:
                parts.append(" | ".join(row_vals))
    return "\n".join(parts)

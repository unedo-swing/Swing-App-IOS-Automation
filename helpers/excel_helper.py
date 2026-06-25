import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment

PASS_FILL  = PatternFill("solid", fgColor="1B8A3E")
FAIL_FILL  = PatternFill("solid", fgColor="CC1A1A")
WHITE_FONT = Font(bold=True, color="FFFFFF")
CENTER     = Alignment(horizontal="center", vertical="center")


class ExcelHelper:
    def __init__(self, file_path):
        self._path = file_path
        self._wb   = openpyxl.load_workbook(file_path)

    # ── Read ───────────────────────────────────────────────────────────────────

    def get_all_rows(self, sheet_name):
        ws = self._sheet(sheet_name)
        headers = [self._str(ws.cell(row=1, column=c).value)
                   for c in range(1, ws.max_column + 1)]
        rows = []
        for r in range(2, ws.max_row + 1):
            row = {h: self._str(ws.cell(row=r, column=i + 1).value)
                   for i, h in enumerate(headers)}
            if any(row.values()):
                rows.append(row)
        return rows

    def get_rows_by_tc_id(self, sheet_name, tc_id):
        return [r for r in self.get_all_rows(sheet_name)
                if r.get("TC_ID", "").strip().lower() == tc_id.strip().lower()]
    
    def get_rows_by_action(self, sheet_name, action):
        return [r for r in self.get_all_rows(sheet_name)
                if r.get("ACTION", "").strip().lower() == action.strip().lower()]

    def get_copywriting(self, key: str, sheet_name: str = "COPYWRITING") -> str:
        """Return the VALUE for the given KEY from the copywriting sheet."""
        for row in self.get_all_rows(sheet_name):
            if row.get("KEY", "").strip() == key.strip():
                return row.get("VALUE", "")
        raise KeyError(f"Copywriting key '{key}' not found in sheet '{sheet_name}'")

    # ── Write result ───────────────────────────────────────────────────────────

    def write_step_result(self, sheet_name, row_index, status, screenshot_path=""):
        ws   = self._sheet(sheet_name)
        col  = self._col_index(ws, "Status") + 1
        cell = ws.cell(row=row_index + 2, column=col)  # +2: header row + 0-based
        cell.value     = status
        cell.fill      = PASS_FILL if status == "PASS" else FAIL_FILL
        cell.font      = WHITE_FONT
        cell.alignment = CENTER

        if screenshot_path:
            ss_col = self._col_index(ws, "Screenshot") + 1
            ss_cell = ws.cell(row=row_index + 2, column=ss_col)
            ss_cell.value = screenshot_path

        self._wb.save(self._path)

    def ensure_sheet(self, sheet_name, headers):
        if sheet_name not in self._wb.sheetnames:
            ws = self._wb.create_sheet(sheet_name)
            for i, h in enumerate(headers, start=1):
                ws.cell(row=1, column=i, value=h)
            self._wb.save(self._path)
        return self._wb[sheet_name]

    def append_row(self, sheet_name, values: dict):
        ws      = self._sheet(sheet_name)
        headers = [self._str(ws.cell(row=1, column=c).value)
                   for c in range(1, ws.max_column + 1)]
        row     = [values.get(h, "") for h in headers]
        ws.append(row)
        self._wb.save(self._path)

    def close(self):
        self._wb.close()

    # ── Internal ───────────────────────────────────────────────────────────────

    def _sheet(self, name):
        if name not in self._wb.sheetnames:
            raise ValueError(f"Sheet '{name}' not found. Available: {self._wb.sheetnames}")
        return self._wb[name]

    def _col_index(self, ws, header_name):
        for c in range(1, ws.max_column + 1):
            if self._str(ws.cell(row=1, column=c).value).lower() == header_name.lower():
                return c - 1
        raise ValueError(f"Column '{header_name}' not found")

    @staticmethod
    def _str(value):
        return "" if value is None else str(value).strip()

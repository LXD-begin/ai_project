import json

from openpyxl import load_workbook


def read_excel_cases(file_path, sheet_name):
    workbook = load_workbook(file_path, data_only=True)
    sheet = workbook[sheet_name]

    headers = [cell.value for cell in sheet[1]]
    cases = []

    for row in sheet.iter_rows(min_row=2, values_only=True):
        case = dict(zip(headers, row))

        if not case.get("path"):
            continue

        if case.get("data"):
            case["data"] = json.loads(case["data"])
        else:
            case["data"] = {}

        cases.append(case)

    return cases

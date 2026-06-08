import pytest

from common.api_base import Api_Base
from common.excel_reader import read_excel_cases
from seetings import DATA_DIR


CASES = read_excel_cases(f"{DATA_DIR}/test_data.xlsx", "\u8bd5\u7b97\u63a5\u53e3")


@pytest.mark.excel
@pytest.mark.parametrize("case", CASES)
def test_premium_trial_from_excel(case):
    api = Api_Base({"Content-Type": "application/json"})

    if case["is_token"]:
        api.get_token({})

    response = api.api_requests_send(
        data=case["data"],
        url=case["path"],
        method=case["method"],
        is_token=case["is_token"],
    )

    assert response.get("code") == 200

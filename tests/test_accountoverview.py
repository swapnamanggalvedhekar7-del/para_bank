import pytest

from para_bank.pages.acc_overviewpage import AccountOverviewPage


def test_validate_account_overview(auth_page):
    accout_overview = AccountOverviewPage(auth_page)
    accout_overview.verify_overview_page()
    accout_overview.validate_account_balance()
    accout_overview.validate_total_balance()


from para_bank.conftest import auth_page
from para_bank.pages.acc_overviewpage import AccountOverviewPage
from para_bank.pages.opennewaccountpage import Openaccount


def test_opennewaccount(auth_page):
    accout_overview = AccountOverviewPage(auth_page)
    opennewaccount = Openaccount(auth_page)
    accout_overview.openaccount_link_is_clickable()
    opennewaccount.validate_account_dd()
    account_id = opennewaccount.verify_openaccount_savings()
    opennewaccount.validate_accounts_id_table(account_id)
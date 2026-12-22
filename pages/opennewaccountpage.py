import re

from playwright.sync_api import expect

from para_bank.pages.acc_overviewpage import AccountOverviewPage


class Openaccount:
    def __init__(self, browser_page):
        self.page = browser_page
        self.select_account_dd = self.page.locator("#type")
        self.from_account_dd = self.page.locator("#fromAccountId")
        self.openaccountbutton = self.page.get_by_role("button", name="Open New Account")
        self.accountid = self.page.locator("#newAccountId")
        self.accounts_overviewlink = self.page.get_by_role("link",name="Accounts Overview")
        self.success_message = self.page.get_by_text("Account Opened!")

    def check_url(self):
        expect(self.page).to_have_url(re.compile(r"/openaccount\.htm"))

    def validate_account_dd(self):
        expect(self.select_account_dd.locator("option")).to_have_text(["CHECKING", "SAVINGS"])

    def open_account(self, account_type):
        self.select_account_dd.select_option(label=account_type)
        self.from_account_dd.select_option(index=0)
        self.openaccountbutton.click()
        expect(self.success_message).to_be_visible()
        expect(self.accountid).to_have_text(re.compile(r"\d+"))
        account_id = self.accountid.inner_text()
        return account_id.strip()

    def verify_openaccount_savings(self):
        return self.open_account("SAVINGS")

    def verify_openaccount_checkings(self):
        return self.open_account("CHECKING")

    def validate_accounts_id_table(self, account_id):
        self.accounts_overviewlink.click()
        overview = AccountOverviewPage(self.page)
        expect(overview.table.get_by_role("link", name=account_id, exact=True)).to_be_visible()


from playwright.sync_api import expect


class AccountOverviewPage:
    def __init__(self,browser_page):
        self.page = browser_page
        self.title = browser_page.title
        self.table = browser_page.locator("#accountTable")
        self.header = self.table.locator("thead tr th")
        self.rows = self.table.locator("tbody tr")
        self.openaccountlink = self.page.get_by_text("Open New Account")
        self.transferfundslink = self.page.get_by_role("link", name="Transfer Funds")
        self.BillPaylink = self.page.get_by_role("link", name="Bill Pay")
        self.FindTransactionslink = self.page.get_by_role("link", name="Find Transactions")
        self.UpdateContactInfolink = self.page.get_by_role("link", name="Update Contact Info")
        self.RequestLoanlink = self.page.get_by_role("link", name="Request Loan")


    def verify_overview_page(self):
        expect(self.page).to_have_title("ParaBank | Accounts Overview")

    def validate_header(self):
        headers = self.header.all_inner_texts()
        return headers

    def validate_total_balance(self):
        total_text = self.table.get_by_text("Total", exact=True)
        total_row = total_text.locator("xpath=../..")
        total_balance_amount = total_row.locator("td").nth(1).inner_text()
        return total_balance_amount

    def validate_account_balance(self):
        first_row = self.rows.first
        expect(first_row.get_by_role("link")).to_be_visible()
        balance = first_row.locator("td").nth(1)
        expect(balance).to_contain_text("$")
        return balance.inner_text()

    def validate_listof_accountservices(self):
        list_of_account_services = ["Open New Account","Transfer Funds","Bill Pay","Find Transactions","Update Contact Info","Request Loan"]
        assert self.openaccountlink in list_of_account_services
        assert self.TransferFundslink in list_of_account_services
        assert self.BillPaylink in list_of_account_services
        assert self.FindTransactionslink in list_of_account_services
        assert self.UpdateContactInfolink in list_of_account_services
        assert self.RequestLoanlink in list_of_account_services

    def openaccount_link_is_clickable(self):
        expect(self.openaccountlink).to_be_visible()
        self.openaccountlink.click()

    def validate_account_nos(self):
        for row in self.rows:
            account = row.locator("td").nth(0).all_inner_text()
            return account

    def update_contact_info(self):
        expect(self.UpdateContactInfolink).to_be_visible()
        self.UpdateContactInfolink.click()
        expect(self.page).to_have_title("ParaBank | Update Profile")
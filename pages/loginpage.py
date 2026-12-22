from playwright.sync_api import expect


class LoginPage:
    def __init__(self, browser_page):
        self.page = browser_page
        self.username = browser_page.locator("input[name='username']")
        self.password = browser_page.locator("input[name='password']")
        self.login_button = browser_page.get_by_role("button",name="Log In")
        self.logout_button = browser_page.get_by_text("Log Out")

    def launch_url(self):
        self.page.goto("https://parabank.parasoft.com/parabank")
        expect(self.page).to_have_title("ParaBank | Welcome | Online Banking")

    def verify_username(self,username):
        self.username.fill(username)

    def verify_password(self,password):
        self.password.fill(password)

    def verify_login(self):
        self.login_button.click()

    def verify_logout(self):
        self.logout_button.click()
        expect(self.page).to_have_title("ParaBank | Accounts Overview")
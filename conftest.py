from para_bank.pages.loginpage import LoginPage
import pytest
from faker import Faker
from playwright.sync_api import expect
import uuid

fake = Faker("en_IN")  # Indian-style names and addresses
BASE_URL="https://parabank.parasoft.com/parabank"


@pytest.fixture(scope="session")
def browser_context(browser):
    context = browser.new_context()
    yield context
    context.close()

@pytest.fixture(scope="function")
def browser_page(browser_context):
    page = browser_context.new_page()
    yield page
    page.close()

def generate_user():
    password = fake.password(length=12, special_chars=False)
    return {
        "customer.firstName": fake.first_name(),
        "customer.lastName": fake.last_name(),
        "customer.address.street": fake.street_address().replace("\n", " "),
        "customer.address.city": fake.city(),
        "customer.address.state": fake.state(),
        "customer.address.zipCode": fake.postcode(),
        "customer.phoneNumber": fake.numerify("9#########"),
        "customer.ssn": fake.numerify("#########"),
        "customer.username": f"qa_{uuid.uuid4().hex[:8]}",
        "customer.password": password,
        "repeatedPassword": password,
    }


@pytest.fixture(scope="session")
def credentials(browser):
    user = generate_user()

    context = browser.new_context()
    page = context.new_page()
    page.goto(f"{BASE_URL}/register.htm")

    for name, value in user.items():
        page.locator(f"input[name='{name}']").fill(value)

    page.get_by_role("button", name="Register").click()
    expect(page.get_by_text("Your account was created successfully")).to_be_visible()
    context.close()

    return {
        "username": user["customer.username"],
        "password": user["customer.password"],
    }

@pytest.fixture(scope= "session",params=[("testbank","test123")])
def auth_state(browser,request):
    context = browser.new_context()
    page = context.new_page()
    login_page = LoginPage(page)
    username, password = request.param
    login_page.launch_url()
    login_page.verify_username(username)
    login_page.verify_password(password)
    login_page.verify_login()
    expect(page).to_have_title("ParaBank | Accounts Overview")
    context.storage_state(path="auth.json")
    context.close()
    return "auth.json"


@pytest.fixture
def auth_page(page, credentials):
    login = LoginPage(page)
    login.launch_url()
    login.verify_username(credentials["username"])
    login.verify_password(credentials["password"])
    login.verify_login()
    expect(login.logout_button).to_be_visible()
    return page

@pytest.fixture(scope= "function",params=[("testbank","test123")])
def login(context,request):
    page = context.new_page()
    login_page = LoginPage(page)
    username, password = request.param
    login_page.verify_username(username)
    login_page.verify_password(password)
    login_page.verify_login()
    yield page
    try:
        login_page.verify_logout()
    finally:
        context.close()
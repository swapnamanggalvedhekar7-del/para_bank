from playwright.sync_api import expect


class Updatecontactinfo:
    def __init__(self,browser_page):
        self.page = browser_page

        self.firstname = self.page.locator("input[name='customer.firstName']")
        self.lastname = self.page.locator("input[name='customer.lastName']")
        self.address = self.page.locator("input[name='customer.address.street']")
        self.city = self.page.locator("input[name='customer.address.city']")
        self.state = self.page.locator("input[name='customer.address.state']")
        self.zip_code = self.page.locator("input[name='customer.address.zipCode']")
        self.phoneno = self.page.locator("input[name='customer.phoneNumber']")
        self.update_profile_button = self.page.get_by_role("button",name="Update Profile")
        self.error_message_empty_address=self.page.get_by_text("Address is required.")
        self.heading_for_profile = self.page.get_by_role("heading", name="Profile Updated")

    def enter_firstname(self,firstname):
        expect(self.firstname).to_be_editable()
        self.firstname.fill(firstname)

    def enter_lastname(self,lastname):
        expect(self.lastname).to_be_editable()
        self.lastname.fill(lastname)

    def enter_address(self,address):
        expect(self.address).to_be_editable()
        self.address.fill(address)

    def enter_city(self,city):
        expect(self.city).to_be_editable()
        self.city.fill(city)

    def enter_state(self,state):
        expect(self.state).to_be_editable()
        self.state.fill(state)

    def enter_zip_code(self,zip_code):
        expect(self.zip_code).to_be_editable()
        self.zip_code.fill(zip_code)

    def enter_phoneno(self,phoneno):
        expect(self.phoneno).to_be_editable()
        self.phoneno.fill(phoneno)

    def update_contact_info(self):
        expect(self.update_profile_button).to_be_visible()
        expect(self.update_profile_button).to_be_enabled()
        self.update_profile_button.click()

    def verify_profile_updated(self):
        expect(self.heading_for_profile).to_be_visible()

    def update_empty_address(self):
        expect(self.error_message_empty_address).to_be_visible()

    def wait_for_form_loaded(self):
        expect(self.firstname).not_to_have_value("")
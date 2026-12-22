from para_bank.pages.acc_overviewpage import AccountOverviewPage
from para_bank.pages.updatecontactinfopage import Updatecontactinfo
import pytest

@pytest.mark.parametrize("first_name,last_name,address,city,state,zip_code",[("Swara","joshi","Thakre road,Mumbai","Mumbai","MH","411101")])
def test_update_contact_info(auth_page,first_name,last_name,address,city,state,zip_code):
    accout_overview = AccountOverviewPage(auth_page)
    accout_overview.update_contact_info()
    updatecontactinfo = Updatecontactinfo(auth_page)
    updatecontactinfo.enter_firstname(first_name)
    updatecontactinfo.enter_lastname(last_name)
    updatecontactinfo.enter_address(address)
    updatecontactinfo.enter_city(city)
    updatecontactinfo.enter_state(state)
    updatecontactinfo.enter_zip_code(zip_code)
    updatecontactinfo.update_contact_info()

@pytest.mark.parametrize("first_name,last_name,city,state,zip_code,address",[("Swara","joshi","Mumbai","MH","411101","")])
def test_update_contact_info_empty_address(auth_page,first_name,last_name,address,city,state,zip_code):
    accout_overview = AccountOverviewPage(auth_page)
    accout_overview.update_contact_info()
    updatecontactinfo = Updatecontactinfo(auth_page)
    updatecontactinfo.enter_firstname(first_name)
    updatecontactinfo.enter_lastname(last_name)
    updatecontactinfo.enter_city(city)
    updatecontactinfo.enter_state(state)
    updatecontactinfo.enter_zip_code(zip_code)
    updatecontactinfo.update_contact_info()
    updatecontactinfo.enter_address(address)
    updatecontactinfo.update_empty_address()

@pytest.mark.parametrize("first_name,last_name,city,state,zip_code,address,phone_no",[("Swara","joshi","Mumbai","MH","411101","vsd","")])
def test_update_contact_info_empty_phoneno(auth_page,first_name,last_name,address,city,state,zip_code,phone_no):
    accout_overview = AccountOverviewPage(auth_page)
    accout_overview.update_contact_info()
    updatecontactinfo = Updatecontactinfo(auth_page)
    updatecontactinfo.wait_for_form_loaded()
    updatecontactinfo.enter_firstname(first_name)
    updatecontactinfo.enter_lastname(last_name)
    updatecontactinfo.enter_address(address)
    updatecontactinfo.enter_city(city)
    updatecontactinfo.enter_state(state)
    updatecontactinfo.enter_zip_code(zip_code)
    updatecontactinfo.enter_phoneno(phone_no)
    updatecontactinfo.update_contact_info()
    updatecontactinfo.verify_profile_updated()



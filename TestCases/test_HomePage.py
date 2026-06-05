from selenium.webdriver.support.expected_conditions import alert_is_present

from PageObjectModel.HomePage import HomePage
from Utilities.ReadProperties import Readconfig
from time import sleep
import pytest

class Test_HomePage:

    baseurl = Readconfig.get_application_URL()
    msg = "Hello People"

    @pytest.mark.test_01
    def test_01_message_check_validation(self,setup):
        self.driver = setup
        self.driver.get(self.baseurl)
        self.hp = HomePage(self.driver)
        self.hp.simple_form()
        sleep(1)
        self.hp.user_message(self.msg)
        sleep(1)
        self.hp.get_checked()
        preview = self.hp.your_message()
        assert self.msg in preview.text

    @pytest.mark.test_02
    def test_02_checkbox_validation(self,setup):
        self.driver = setup
        self.driver.get(self.baseurl)
        self.hp = HomePage(self.driver)
        self.hp.check_box()
        self.hp.click_checkbox()
        msg = self.hp.check_message()
        sleep(1)
        assert msg.is_displayed()
        self.hp.click_checkbox()
        sleep(1)

    @pytest.mark.test_03
    def test_03_dropdown_validation(self, setup):
        self.driver = setup
        self.driver.get(self.baseurl)
        self.hp = HomePage(self.driver)
        self.hp.select_dd()
        sleep(2)
        days = ['Monday',"Friday"]
        self.hp.select_option(days[0])
        sleep(2)
        preview = self.hp.day_selected()
        print(preview.text)
        assert days[0] in preview.text
        self.hp.select_option(days[1])
        sleep(2)
        print(preview.text)
        assert days[1] in preview.text


    @pytest.mark.test_04
    def test_04_radiobutton_validation(self,setup):
        self.driver = setup
        self.driver.get(self.baseurl)
        self.hp = HomePage(self.driver)
        self.hp.radio_button()
        val = ["Male","Female"]
        sleep(2)
        self.hp.radio_click(val[0])
        self.hp.get_value()
        sleep(2)
        preview = self.hp.get_msg()
        assert val[0] in preview.text
        self.hp.radio_click(val[1])
        self.hp.get_value()
        sleep(2)
        assert val[1] in preview.text

    @pytest.mark.test_05
    def test_05_js_alerts_handling(self, setup):
        self.driver = setup
        self.driver.get(self.baseurl)
        self.hp = HomePage(self.driver)
        self.hp.js_click()
        sleep(1)
        self.hp.click_me_1st()
        alert = self.driver.switch_to.alert
        alert.accept()
        sleep(1)
        self.hp.click_me_2nd()
        confirm = self.driver.switch_to.alert
        confirm.dismiss()
        sleep(1)
        self.hp.click_me_3rd()
        prompt = self.driver.switch_to.alert
        prompt.send_keys("Javascript")
        prompt.accept()
        print("The test has passed")








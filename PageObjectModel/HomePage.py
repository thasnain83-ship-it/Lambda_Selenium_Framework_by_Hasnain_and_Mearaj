from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:

    simple_form_xpath = '//a[text()="Simple Form Demo"]'
    user_message_xpath = '//input[@id="user-message"]'
    get_checked_xpath = '//button[@id="showInput"]'
    your_message_xpath = '//p[@id="message"]'
    check_box_xpath = '//a[text() = "Checkbox Demo"]'
    click_checkbox_xpath = '(//input[@type="checkbox"])[1]'
    check_message_xpath = '//p[text()="Checked!"]'
    select_dd_xpath = '//a[text()="Select Dropdown List"]'
    select_option_xpath = '//select[@id="select-demo"]'
    day_selected_xpath = '//p[@class="selected-value text-size-14"]'
    radiobutton_xpath = '//a[text()="Radio Buttons Demo"]'
    # male_rd_xpath = '//input[@value="Male"]'
    # female_rd_xpath = '//input[@value="Female"]'
    get_value_xpath = '//button[text()="Get value"]'
    get_msg_xpath = '//p[@class="text-gray-900 text-size-15 my-10 text-black radiobutton"]'
    javascript_xpath = '//a[text()="Javascript Alerts"]'
    click_me_1 = '(//button[text()="Click Me"])[1]'
    click_me_2 = '(//button[text()="Click Me"])[2]'
    click_me_3 = '(//button[text()="Click Me"])[3]'

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)

    def simple_form(self):
        simple_form = self.wait.until(EC.visibility_of_element_located((By.XPATH,self.simple_form_xpath)))
        simple_form.click()

    def user_message(self,input):
        user_message = self.wait.until(EC.visibility_of_element_located((By.XPATH,self.user_message_xpath)))
        user_message.send_keys(input)

    def get_checked(self):
        get_checked = self.wait.until(EC.visibility_of_element_located((By.XPATH,self.get_checked_xpath)))
        get_checked.click()

    def your_message(self):
        your_message = self.wait.until(EC.visibility_of_element_located((By.XPATH,self.your_message_xpath)))
        return your_message

    def check_box(self):
        check_box = self.wait.until(EC.visibility_of_element_located((By.XPATH,self.check_box_xpath)))
        check_box.click()

    def click_checkbox(self):
        checkbox = self.wait.until(EC.visibility_of_element_located((By.XPATH,self.click_checkbox_xpath)))
        checkbox.click()

    def check_message(self):
        check_message = self.wait.until(EC.visibility_of_element_located((By.XPATH,self.check_message_xpath)))
        return check_message

    def select_dd(self):
        select_dd = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.select_dd_xpath)))
        select_dd.click()

    def select_option(self,val):
        select_option = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.select_option_xpath)))
        s = Select(select_option)
        s.select_by_value(value=val)

    def day_selected(self):
        day_selected = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.day_selected_xpath)))
        return day_selected

    def radio_button(self):
        radio_button = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.radiobutton_xpath)))
        radio_button.click()

    def radio_click(self,val):
        radio_click = self.wait.until(EC.visibility_of_element_located((By.XPATH,f'//input[@value="{val}"]')))
        radio_click.click()

    def get_value(self):
        get_value = self.wait.until(EC.visibility_of_element_located((By.XPATH,self.get_value_xpath)))
        get_value.click()

    def get_msg(self):
        get_msg = self.wait.until(EC.visibility_of_element_located((By.XPATH,self.get_msg_xpath)))
        return get_msg

    def js_click(self):
        js_link = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.javascript_xpath)))
        js_link.click()

    def click_me_1st(self):
        click_me_1 = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.click_me_1)))
        click_me_1.click()

    def click_me_2nd(self):
        click_me_2 = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.click_me_2)))
        click_me_2.click()

    def click_me_3rd(self):
        click_me_3 = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.click_me_3)))
        click_me_3.click()











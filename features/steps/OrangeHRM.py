import time
from selenium.webdriver.common.by import By
from behave import  when, then
from selenium.webdriver.support import expected_conditions as EC



@when('enter username and password')
def hrm(context):
     username_field = context.wait_helper.wait_for_element_visibility(By.XPATH,"//input[@placeholder='Username']")
     username_field.send_keys("Admin")
     time.sleep(5)

     password_field = context.wait_helper.wait_for_element_visibility(By.XPATH,"//input[@placeholder='Password']")
     password_field.send_keys("admin123")
     time.sleep(15)

@then('click login button')
def login(context):
     login_button_field = context.wait_helper.wait_for_element_visibility(By.XPATH,"//button[normalize-space()='Login']")
     login_button_field.click()
     time.sleep(5)

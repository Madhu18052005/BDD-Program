from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class WaitHelper:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def wait_for_element_visibility(self, by, locator):
        return self.wait.until(EC.visibility_of_element_located((by, locator)))

    def wait_for_element_clickable(self, by, locator):
        return self.wait.until(EC.element_to_be_clickable((by, locator)))

    def wait_for_element_presence(self, by, locator):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    def wait_for_text_to_be_present(self, by, locator, text):
        return self.wait.until(EC.text_to_be_present_in_element((by, locator), text))

    def wait_for_element_invisible(self, by, locator):
        return self.wait.until(EC.invisibility_of_element_located((by, locator)))

    def wait_for_alert(self):
        return self.wait.until(EC.alert_is_present())

    def wait_for_frame_and_switch(self, by, locator):
        return self.wait.until(EC.frame_to_be_available_and_switch_to_it((by, locator)))

    def wait_for_title_to_be(self, expected_title):
        return self.wait.until(EC.title_is(expected_title))

    def wait_for_title_contains(self, partial_title):
        return self.wait.until(EC.title_contains(partial_title))

    def wait_for_number_of_elements(self, by, locator, expected_count):
        return self.wait.until(lambda d: len(d.find_elements(by, locator)) >= expected_count)


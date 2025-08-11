
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from utils.wait_helper import WaitHelper


def before_all(context):
    context.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    context.driver.maximize_window()
    context.driver.implicitly_wait(5)
    context.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    context.wait_helper = WaitHelper(context.driver)

def after_all(context):
    context.driver.quit()

import os
from datetime import datetime

#
#
# def after_step(context, step):
#     if step.status == 'failed':
#         take_screenshot(context, step)
#
#
# def take_screenshot(context, step):
    # screenshots_dir = os.path.join(os.getcwd(),"screenshot")
    # os.makedirs(screenshorts_dir, exist_ok=True)
    #
    # timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    # file_name = f"{step.name}_{timestamp}.png".replace(" ","_").replace("/","_")
    #
    # file_path = os.path.join(screenshots_dir,file_name)
    #
    # try:
    #     context.driver.save_screenshot(file_path)
    #     print(f"[Screenshot captured]{file_path}")
    # except Exception as e:
    #     print("f[Screenshot error]{e}")
# Arjun I
# 09:38
def after_step(context, step):
    if step.status == 'failed':
        take_screenshot(context, step)

def take_screenshot(context, step):
    # Create screenshots directory if not exists
    screenshots_dir = os.path.join(os.getcwd(), "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)

    # Generate a filename with timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_name = f"{step.name}_{timestamp}.png".replace(" ", "_").replace("/", "_")


    file_path = os.path.join(screenshots_dir, file_name)

    # Capture screenshot from Selenium driver
    try:
        context.driver.save_screenshot(file_path)
        print(f"[Screenshot captured] {file_path}")
    except Exception as e:

        print(f"[Screenshot error] {e}")

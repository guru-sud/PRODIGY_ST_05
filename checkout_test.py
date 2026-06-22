from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
# Start Browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

# Open Website
driver.get("https://www.saucedemo.com/")

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

assert "inventory" in driver.current_url
print("✅ Login Successful")

# Add Items to Cart
driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
print("✅ Items Added to Cart")

# Open Cart
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

assert "cart" in driver.current_url
print("✅ Cart Page Verified")

# Checkout
driver.find_element(By.ID, "checkout").click()

assert "checkout-step-one" in driver.current_url
print("✅ Checkout Information Page Verified")

# Fill Checkout Form
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 10)

first_name = wait.until(
    EC.element_to_be_clickable((By.ID, "first-name"))
)
first_name.send_keys("Sudharshan")

driver.find_element(By.ID, "last-name").send_keys("Guru")
driver.find_element(By.ID, "postal-code").send_keys("518501")

driver.find_element(By.ID, "continue").click()

assert "checkout-step-two" in driver.current_url
print("✅ Checkout Overview Page Verified")

# Finish Purchase
driver.find_element(By.ID, "finish").click()

success = driver.find_element(By.CLASS_NAME, "complete-header").text

assert success == "Thank you for your order!"
print("✅ Order Placed Successfully")

time.sleep(3)
driver.quit()
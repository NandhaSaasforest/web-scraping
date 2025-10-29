from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# Wait until at least one card loads (optional but safer)
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Setup ChromeDriver with Service
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://www.tripadvisor.com/Hotel_Review-g187147-d230431-Reviews-Hotel_Astoria_Astotel-Paris_Ile_de_France.html")

# ✅ Find elements by class name

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-test-target='HR_CC_CARD']"))
)

# ✅ Find all matching elements
cards = driver.find_elements(By.CSS_SELECTOR, "div[data-test-target='HR_CC_CARD']")

for card in cards:
    print(card.text)   # or card.get_attribute("innerHTML")

driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.trustpilot.com/review/homezonefurniture.com"
driver.get(url)

# Wait for the reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "article[data-service-review-card-paper='true']"))
)

# Find all review cards
cards = driver.find_elements(By.CSS_SELECTOR, "article[data-service-review-card-paper='true']")

print(f"✅ Found {len(cards)} reviews")

# Extract info from each card
for i, card in enumerate(cards, 1):
    try:
        reviewer = card.find_element(By.CSS_SELECTOR, "span[data-consumer-name-typography='true']").text
    except:
        reviewer = "Anonymous"
    
    try:
        rating = card.find_element(By.CSS_SELECTOR, "img[alt*='Rated']").get_attribute("alt")
    except:
        rating = "N/A"
    
    try:
        date = card.find_element(By.CSS_SELECTOR, "time").get_attribute("datetime")
    except:
        date = "Unknown"
    
    try:
        text = card.find_element(By.CSS_SELECTOR, "div.styles_reviewText__q8Zhv").text
    except:
        text = "No text"

    print(f"\n📝 Review #{i}")
    print(f"👤 {reviewer}")
    print(f"⭐ {rating}")
    print(f"📅 {date}")
    print(f"💬 {text[:200]}...")  # Print first 200 chars

driver.quit()

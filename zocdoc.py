# Not working
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.zocdoc.com/dentist/afshin-nateghi-dds-657409?LocIdent=356550&reason_visit=3305&insuranceCarrier=-1&insurancePlan=-1&dr_specialty=98&isNewPatient=true"
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div[data-test='review']"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "div[data-test='review']")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Reviewer Name
        reviewer = review.find_element(By.CSS_SELECTOR, "[itemprop='name']").text
    except:
        reviewer = "Anonymous"

    try:
        # Rating value (from meta tag)
        rating = review.find_element(By.CSS_SELECTOR, "[itemprop='ratingValue']").get_attribute("content")
    except:
        rating = "N/A"

    try:
        # Review text/body
        body = review.find_element(By.CSS_SELECTOR, "[itemprop='reviewBody']").text.strip()
    except:
        body = "No review text"

    try:
        # Review date
        date = review.find_element(By.CSS_SELECTOR, "[itemprop='datePublished']").text.strip()
    except:
        date = "Unknown date"

    print(f"\n📝 Review #{idx}")
    print(f"👤 Reviewer: {reviewer}")
    print(f"⭐ Rating: {rating}")
    print(f"📅 Date: {date}")
    print(f"💬 Review: {body[:300]}...")

driver.quit()

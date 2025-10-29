# Connection is successfull, but issue with content fetching. Not working
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch browser
driver = webdriver.Chrome()
driver.get("https://www.etsy.com/in-en/listing/4311029143/custom-illustrated-map-scarf-personalize?ls=r&ref=rlp-listing-grid-1&external=1&content_source=8e825ba4356be94d425d74012c698329%253ALT3cc17c9e7d4a6dafcd2c4e0eba1bcab0e086532e&logging_key=8e825ba4356be94d425d74012c698329%3ALT3cc17c9e7d4a6dafcd2c4e0eba1bcab0e086532e")  # Replace with your Etsy product URL
driver.maximize_window()

# Scroll a bit to trigger lazy load
for i in range(3):
    driver.execute_script(f"window.scrollTo(0, document.body.scrollHeight/{3-i});")
    time.sleep(2)

# Wait for review cards
try:
    WebDriverWait(driver, 30).until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "[data-clg-id='WtCard']"))
    )
    print("✅ Reviews section loaded.")
except:
    print("❌ Timeout: No reviews found. Try scrolling more or check selector.")
    driver.quit()
    exit()


# Find all review elements using data-clg-id
reviews = driver.find_elements(By.CSS_SELECTOR, "[data-clg-id='WtCard']")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    # Reviewer name (from aria-label or fallback)
    reviewer_name = "Anonymous"
    aria = review.get_attribute("aria-label")
    if aria and "Read full review from" in aria:
        reviewer_name = aria.replace("Read full review from", "").strip()

    # Rating
    try:
        rating_el = review.find_element(By.CSS_SELECTOR, "[data-clg-id='WtStarRating']")
        rating_label = rating_el.get_attribute("aria-label") or ""
        rating = rating_label.split(" ")[0]
    except:
        rating = "N/A"

    # Review text
    try:
        review_text = review.find_element(By.CSS_SELECTOR, ".shop-review-card__review-text").text.strip()
    except:
        review_text = "No review text"

    # Date
    try:
        date_el = review.find_element(By.XPATH, ".//p/span[contains(@class,'wt-sem-text-secondary')]")
        review_date = date_el.text.strip()
    except:
        review_date = "Unknown date"

    # Purchased item name and link
    try:
        purchase_el = review.find_element(By.CSS_SELECTOR, "[data-clg-id='WtTextLink']")
        purchased_item = purchase_el.text.strip()
        purchased_link = purchase_el.get_attribute("href")
    except:
        purchased_item = "N/A"
        purchased_link = "N/A"

    print(f"\n🛍️  Review #{idx}")
    print(f"👤 Reviewer: {reviewer_name}")
    print(f"⭐ Rating: {rating}/5")
    print(f"📅 Date: {review_date}")
    print(f"💬 Review: {review_text}")
    print(f"🛒 Purchased: {purchased_item}")
    print(f"🔗 Link: {purchased_link}")
    print("-" * 80)

driver.quit()
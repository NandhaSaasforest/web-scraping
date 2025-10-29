# Not working
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.ubereats.com/store/mcdonalds-3701-pleasanton-rd/Sa3sdU6vR6ebx6R8GdOfXw?surfaceName="  # Replace with actual Uber Eats URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.eh article"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "div.eh article")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Reviewer name
        reviewer_name = review.find_element(By.CSS_SELECTOR, "[data-testid] span").text
    except:
        reviewer_name = "Anonymous"

    try:
        # Star rating (count filled stars)
        stars = review.find_elements(By.CSS_SELECTOR, "svg[title='Star']")
        star_count = len(stars)
    except:
        star_count = "N/A"

    try:
        # Review date
        date_element = review.find_element(By.XPATH, ".//div[contains(@class, 'u9')]")
        date_text = date_element.text
        # Extract just the date part (after the •)
        if "•" in date_text:
            review_date = date_text.split("•")[-1].strip()
        else:
            review_date = date_text
    except:
        review_date = "Unknown date"

    try:
        # Review text
        review_text = review.find_element(By.CSS_SELECTOR, "[data-baseweb='typo-paragraphsmall']").text.strip()
    except:
        review_text = "No review text"

    print(f"\n🍕 Review #{idx}")
    print(f"👤 Reviewer: {reviewer_name}")
    print(f"⭐ Rating: {star_count}/5 stars")
    print(f"📅 Date: {review_date}")
    print(f"💬 Review: {review_text}")
    print("-" * 80)

driver.quit()
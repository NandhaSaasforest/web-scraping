from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.bbb.org/us/mn/saint-paul/profile/restaurants/hickory-hut-0704-96147015/customer-reviews"  # Replace with actual URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li.bpr-review"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "li.bpr-review")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Reviewer name
        reviewer_name = review.find_element(By.CSS_SELECTOR, "h3 span span:last-child").text
    except:
        reviewer_name = "Anonymous"

    try:
        # Review date
        review_date = review.find_element(By.XPATH, ".//p[contains(., 'Date:')]").text.replace("Date:", "").strip()
    except:
        review_date = "Unknown date"

    try:
        # Star rating (count filled stars by checking for data-filled attribute)
        filled_stars = len(review.find_elements(By.CSS_SELECTOR, "svg[data-filled]"))
        total_stars = len(review.find_elements(By.CSS_SELECTOR, ".star-rating svg"))
        star_rating = f"{filled_stars}/{total_stars}"
        
        # Also get the visually hidden rating text
        visually_hidden_rating = review.find_element(By.CSS_SELECTOR, ".visually-hidden:not(:first-child)").text
    except:
        star_rating = "N/A"
        visually_hidden_rating = "N/A"

    try:
        # Review text (the main content div after star rating)
        # Get all div elements and find the one that contains the actual review text
        all_divs = review.find_elements(By.CSS_SELECTOR, "div")
        review_text_div = None
        for div in all_divs:
            # Skip the star rating div and visually hidden span
            if "star-rating" not in div.get_attribute("class") and "visually-hidden" not in div.text:
                if div.text.strip():  # Only consider divs with actual text
                    review_text_div = div
                    break
        
        if review_text_div:
            review_text = review_text_div.text.strip()
        else:
            review_text = "No review text"
    except:
        review_text = "No review text"

    try:
        # Review ID
        review_id = review.get_attribute("id")
    except:
        review_id = "N/A"

    print(f"\n📝 Review #{idx}")
    print(f"🆔 Review ID: {review_id}")
    print(f"👤 Reviewer: {reviewer_name}")
    print(f"📅 Date: {review_date}")
    print(f"⭐ Rating: {star_rating} stars")
    print(f"📊 Rating (Hidden): {visually_hidden_rating}")
    print(f"💬 Review: {review_text[:300]}{'...' if len(review_text) > 300 else ''}")
    print("-" * 80)

driver.quit()
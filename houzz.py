from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.houzz.com/professionals/architects-and-building-designers/v-r-architecture-studio-pfvwus-pf~29201983"  # Replace with actual Houzz URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.review-item"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "div.review-item")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Reviewer user ID/name
        reviewer_name = review.find_element(By.CSS_SELECTOR, "span.hz-user-name").text
    except:
        reviewer_name = "Anonymous"

    try:
        # Reviewer initial (from profile icon)
        reviewer_initial = review.find_element(By.CSS_SELECTOR, "a.sc-6u80a8-0").text
    except:
        reviewer_initial = "N/A"

    try:
        # Star rating (count highlighted stars)
        highlighted_stars = len(review.find_elements(By.CSS_SELECTOR, ".hz-star-rate--highlighted"))
        total_stars = len(review.find_elements(By.CSS_SELECTOR, ".hz-star-rate"))
        star_rating = f"{highlighted_stars}/{total_stars}"
        
        # Also get the screen reader text for accessibility
        sr_rating = review.find_element(By.CSS_SELECTOR, ".sr-only").text
    except:
        star_rating = "N/A"
        sr_rating = "N/A"

    try:
        # Review text
        review_text = review.find_element(By.CSS_SELECTOR, ".review-item__body-string").text.strip()
    except:
        review_text = "No review text"

    try:
        # Review date
        review_date = review.find_element(By.CSS_SELECTOR, ".review-item__time-created span").text
    except:
        review_date = "Unknown date"

    try:
        # Helpful button status
        helpful_button = review.find_element(By.CSS_SELECTOR, "[aria-label='Helpful']")
        helpful_pressed = helpful_button.get_attribute("aria-pressed") == "true"
        helpful_status = "Pressed" if helpful_pressed else "Not pressed"
    except:
        helpful_status = "N/A"

    try:
        # Check if there are images in the review
        has_images = len(review.find_elements(By.CSS_SELECTOR, ".review-item__images *")) > 0
        images_status = "Has images" if has_images else "No images"
    except:
        images_status = "N/A"

    print(f"\n🏠 Review #{idx}")
    print(f"👤 Reviewer: {reviewer_name} ({reviewer_initial})")
    print(f"⭐ Rating: {star_rating} stars")
    print(f"📊 Rating (SR): {sr_rating}")
    print(f"📅 Date: {review_date}")
    print(f"💬 Review: {review_text}")
    print(f"👍 Helpful Status: {helpful_status}")
    print(f"🖼️  Images: {images_status}")
    print("-" * 80)

driver.quit()
# Not working asking captcha
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.doordash.com/store/little-italy-pasta-san-francisco-1285146/83204044/?cursor=eyJzZWFyY2hfaXRlbV9jYXJvdXNlbF9jdXJzb3IiOnsicXVlcnkiOiJyZXN0YXVyYW50cyIsIml0ZW1faWRzIjpbXSwic2VhcmNoX3Rlcm0iOiJyZXN0YXVyYW50IiwidmVydGljYWxfaWQiOi05OTksInZlcnRpY2FsX25hbWUiOiJhbGwiLCJxdWVyeV9pbnRlbnQiOiJTVE9SRV9SWCJ9LCJzdG9yZV9wcmltYXJ5X3ZlcnRpY2FsX2lkcyI6WzEsNCwxMDAzMzIsMTAwMzMzLDE3NSwxNzYsMTc3LDE3OSwxOTMsMTk1XX0=&pickup=false"  # Replace with actual DoorDash URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 25).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.sc-cd15799c-0"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "div.sc-cd15799c-0")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Reviewer name initial (from profile icon)
        reviewer_initial = review.find_element(By.CSS_SELECTOR, "[data-testid='generated-profile-display-name']").text
    except:
        reviewer_initial = "N/A"

    try:
        # Reviewer full name
        reviewer_name = review.find_element(By.CSS_SELECTOR, "span.sc-aXZVg.gWOuAR").text
    except:
        reviewer_name = "Anonymous"

    try:
        # Reviewer contributions
        contributions = review.find_element(By.CSS_SELECTOR, "span.sc-aXZVg.bkaTfw").text
    except:
        contributions = "N/A"

    try:
        # Star rating (count filled stars)
        filled_stars = len(review.find_elements(By.CSS_SELECTOR, "svg[aria-hidden='true'] path:not([fill-rule])"))
        # Count empty stars (with fill-rule attribute)
        empty_stars = len(review.find_elements(By.CSS_SELECTOR, "svg[aria-hidden='true'] path[fill-rule]"))
        total_stars = filled_stars + empty_stars
        star_rating = f"{filled_stars}/{total_stars}"
    except:
        star_rating = "N/A"

    try:
        # Review date
        review_date = review.find_element(By.CSS_SELECTOR, "span.sc-aXZVg.gBtKso").text
    except:
        review_date = "Unknown date"

    try:
        # Order type
        order_type_elements = review.find_elements(By.CSS_SELECTOR, "span.sc-aXZVg.gBtKso")
        if len(order_type_elements) > 1:
            order_type = order_type_elements[1].text.replace("•", "").strip()
        else:
            order_type = "N/A"
    except:
        order_type = "N/A"

    try:
        # Review text
        review_text = review.find_element(By.CSS_SELECTOR, "span.sc-c867bb8e-2").text.strip()
    except:
        review_text = "No review text"

    try:
        # Profile color (indicates user identity)
        profile_color_element = review.find_element(By.CSS_SELECTOR, "div.sc-38bbdb7a-1")
        profile_color = profile_color_element.get_attribute("color")
    except:
        profile_color = "N/A"

    print(f"\n🍱 Review #{idx}")
    print(f"👤 Reviewer: {reviewer_name} ({reviewer_initial})")
    print(f"📊 Contributions: {contributions}")
    print(f"⭐ Rating: {star_rating} stars")
    print(f"📅 Date: {review_date}")
    print(f"📦 Order Type: {order_type}")
    print(f"🎨 Profile Color: {profile_color}")
    print(f"💬 Review: {review_text[:300]}{'...' if len(review_text) > 300 else ''}")
    print("-" * 80)

driver.quit()
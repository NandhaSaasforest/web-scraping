from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.capterra.in/software/149253/keka#reviews"  # Replace with actual Capterra URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.review-card"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "div.review-card")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Reviewer name
        reviewer_name = review.find_element(By.CSS_SELECTOR, ".fw-600.mb-1").text.strip()
    except:
        reviewer_name = "Anonymous"

    try:
        # Reviewer role and location
        reviewer_role = review.find_element(By.CSS_SELECTOR, ".fs-4.text-neutral-90.mb-1").text
    except:
        reviewer_role = "N/A"

    try:
        # Verification status
        verification = review.find_element(By.XPATH, ".//div[contains(., 'Verified LinkedIn User')]").text
    except:
        verification = "Not verified"

    try:
        # Company information
        company_info = review.find_elements(By.CSS_SELECTOR, ".fs-4.text-neutral-90.mb-1")[1].text
    except:
        company_info = "N/A"

    try:
        # Software usage duration
        usage_duration = review.find_element(By.XPATH, ".//div[contains(., 'Used the Software for:')]").text
    except:
        usage_duration = "N/A"

    try:
        # Review date
        review_date = review.find_element(By.XPATH, ".//div[contains(., 'December') or contains(., 'January') or contains(., 'February') or contains(., 'March') or contains(., 'April') or contains(., 'May') or contains(., 'June') or contains(., 'July') or contains(., 'August') or contains(., 'September') or contains(., 'October') or contains(., 'November')]").text
    except:
        review_date = "Unknown date"

    try:
        # Review title
        review_title = review.find_element(By.CSS_SELECTOR, "h3.fs-3").text.strip('"')
    except:
        review_title = "No title"

    try:
        # Overall rating
        overall_rating = review.find_element(By.CSS_SELECTOR, ".star-rating-component span.ms-1").text
    except:
        overall_rating = "N/A"

    try:
        # Count filled stars (icon-star) vs empty stars (icon-star-o)
        filled_stars = len(review.find_elements(By.CSS_SELECTOR, ".icon-star"))
        empty_stars = len(review.find_elements(By.CSS_SELECTOR, ".icon-star-o"))
        total_stars = filled_stars + empty_stars
        star_count = f"{filled_stars}/{total_stars}"
    except:
        star_count = "N/A"

    try:
        # Main review text
        review_text = review.find_element(By.CSS_SELECTOR, ".fs-4.lh-2.text-neutral-99 span").text
    except:
        review_text = "No review text"

    try:
        # Pros section
        pros_section = review.find_element(By.XPATH, ".//div[contains(., 'Pros:')]")
        pros_text = pros_section.find_element(By.XPATH, "following-sibling::div[1]").text
    except:
        pros_text = "N/A"

    try:
        # Cons section
        cons_section = review.find_element(By.XPATH, ".//div[contains(., 'Cons:')]")
        cons_text = cons_section.find_element(By.XPATH, "following-sibling::div[1]").text
    except:
        cons_text = "N/A"

    try:
        # Reviewer source
        reviewer_source = review.find_element(By.XPATH, ".//div[contains(., 'Reviewer Source')]").text.replace("Reviewer Source", "").strip()
    except:
        reviewer_source = "N/A"

    try:
        # Profile image
        profile_img = review.find_element(By.CSS_SELECTOR, "img.rounded-circle").get_attribute("src")
    except:
        profile_img = "N/A"

    try:
        # Review ID from data attribute
        review_id = review.get_attribute("data-translation-id")
    except:
        review_id = "N/A"

    print(f"\n📊 Review #{idx}")
    print(f"🆔 Review ID: {review_id}")
    print(f"👤 Reviewer: {reviewer_name}")
    print(f"💼 Role: {reviewer_role}")
    print(f"✅ Verification: {verification}")
    print(f"🏢 Company: {company_info}")
    print(f"⏰ Usage: {usage_duration}")
    print(f"📅 Date: {review_date}")
    print(f"📝 Title: {review_title}")
    print(f"⭐ Overall Rating: {overall_rating}/5 ({star_count} stars)")
    print(f"💬 Review: {review_text[:200]}...")
    print(f"✅ Pros: {pros_text[:150]}...")
    print(f"❌ Cons: {cons_text[:150]}...")
    print(f"📋 Source: {reviewer_source}")
    print(f"🖼️ Profile Image: {profile_img[:50]}...")
    print("-" * 80)

driver.quit()
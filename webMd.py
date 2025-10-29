from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://reviews.webmd.com/drugs/drugreview-17406-pioglitazone-oral"  # Replace with actual WebMD URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.review-details-holder"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "div.review-details-holder")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Patient demographics
        details_text = review.find_element(By.CSS_SELECTOR, ".details").text
    except:
        details_text = "N/A"

    try:
        # Review date
        date = review.find_element(By.CSS_SELECTOR, ".date").text.strip()
    except:
        date = "Unknown date"

    try:
        # Medical condition
        condition = review.find_element(By.CSS_SELECTOR, ".condition").text.replace("Condition: ", "").strip()
    except:
        condition = "N/A"

    try:
        # Overall rating
        overall_rating = review.find_element(By.CSS_SELECTOR, ".overall-rating strong").text.replace("Overall rating", "").strip()
    except:
        overall_rating = "N/A"

    try:
        # Category ratings - Effectiveness
        effectiveness_rating = len(review.find_elements(By.CSS_SELECTOR, ".categories section:nth-child(1) .webmd-icon-star-on"))
    except:
        effectiveness_rating = "N/A"

    try:
        # Category ratings - Ease of Use
        ease_of_use_rating = len(review.find_elements(By.CSS_SELECTOR, ".categories section:nth-child(2) .webmd-icon-star-on"))
    except:
        ease_of_use_rating = "N/A"

    try:
        # Category ratings - Satisfaction
        satisfaction_rating = len(review.find_elements(By.CSS_SELECTOR, ".categories section:nth-child(3) .webmd-icon-star-on"))
    except:
        satisfaction_rating = "N/A"

    try:
        # Review text - click "Read More" if available
        try:
            read_more_btn = review.find_element(By.CSS_SELECTOR, ".readMore")
            driver.execute_script("arguments[0].click();", read_more_btn)
            time.sleep(1)
        except:
            pass
        
        # Get full review text
        description_text = review.find_element(By.CSS_SELECTOR, ".description-text").text
    except:
        description_text = "No review text"

    try:
        # Helpful votes
        helpful_votes = review.find_element(By.CSS_SELECTOR, ".likes").text.strip()
    except:
        helpful_votes = "0"

    print(f"\n📝 Review #{idx}")
    print(f"👤 Patient Details: {details_text}")
    print(f"📅 Date: {date}")
    print(f"🏥 Condition: {condition}")
    print(f"⭐ Overall Rating: {overall_rating}/5")
    print(f"📊 Effectiveness: {effectiveness_rating}/5")
    print(f"🔄 Ease of Use: {ease_of_use_rating}/5")
    print(f"😊 Satisfaction: {satisfaction_rating}/5")
    print(f"👍 Helpful Votes: {helpful_votes}")
    print(f"💬 Review: {description_text[:300]}{'...' if len(description_text) > 300 else ''}")
    print("-" * 80)

driver.quit()
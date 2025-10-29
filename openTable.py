from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.opentable.com/state-social-house?originId=818913f2-3ea3-4f2f-a762-7202e3198c60&corrid=818913f2-3ea3-4f2f-a762-7202e3198c60&avt=eyJ2IjoyLCJtIjoxLCJwIjowLCJzIjowLCJuIjowfQ"  # Replace with actual URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li[data-test='reviews-list-item']"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "li[data-test='reviews-list-item']")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Reviewer name
        reviewer_name = review.find_element(By.CSS_SELECTOR, ".RUDcRcUiZI4-").text
    except:
        reviewer_name = "Anonymous"

    try:
        # Reviewer location and total reviews
        reviewer_info = review.find_element(By.CSS_SELECTOR, ".H-luDvpOa3g-").text
    except:
        reviewer_info = "N/A"

    try:
        # VIP badge (if exists)
        vip_badge = review.find_element(By.CSS_SELECTOR, "[data-test='vip-badge']").text
    except:
        vip_badge = "Regular user"

    try:
        # Overall star rating (count filled stars)
        filled_stars = len(review.find_elements(By.CSS_SELECTOR, "[data-testid='star-full']"))
        empty_stars = len(review.find_elements(By.CSS_SELECTOR, "[data-testid='star-empty']"))
        total_stars = filled_stars + empty_stars
        star_rating = f"{filled_stars}/{total_stars}"
    except:
        star_rating = "N/A"

    try:
        # Numeric rating
        numeric_rating = review.find_element(By.CSS_SELECTOR, ".tSiVMQB9es0-").text
    except:
        numeric_rating = "N/A"

    try:
        # Visit date
        visit_date = review.find_element(By.CSS_SELECTOR, ".iLkEeQbexGs-").text
    except:
        visit_date = "Unknown date"

    try:
        # Category ratings
        category_ratings = {}
        category_items = review.find_elements(By.CSS_SELECTOR, ".-k5xpTfSXac-")
        for item in category_items:
            text = item.text
            if "Overall" in text:
                category_ratings["Overall"] = text.split("Overall")[1].strip()
            elif "Food" in text:
                category_ratings["Food"] = text.split("Food")[1].strip()
            elif "Service" in text:
                category_ratings["Service"] = text.split("Service")[1].strip()
            elif "Ambience" in text:
                category_ratings["Ambience"] = text.split("Ambience")[1].strip()
    except:
        category_ratings = {}

    try:
        # Review text - click "Read more" if available
        try:
            read_more_btn = review.find_element(By.CSS_SELECTOR, "button.YFUbwTI869k-")
            driver.execute_script("arguments[0].click();", read_more_btn)
            time.sleep(1)
        except:
            pass
        
        # Get review text
        review_text = review.find_element(By.CSS_SELECTOR, "[data-test='wrapper-tag']").text
    except:
        review_text = "No review text"

    try:
        # Helpful votes section
        helpful_section = review.find_element(By.CSS_SELECTOR, "[data-test='review-helpfulness']").text
    except:
        helpful_section = "N/A"

    print(f"\n🍽️  Review #{idx}")
    print(f"👤 Reviewer: {reviewer_name}")
    print(f"🏆 Status: {vip_badge}")
    print(f"📍 Info: {reviewer_info}")
    print(f"⭐ Star Rating: {star_rating} ({numeric_rating}/5)")
    print(f"📅 Visit: {visit_date}")
    
    # Print category ratings
    if category_ratings:
        print("📊 Category Ratings:")
        for category, rating in category_ratings.items():
            print(f"   {category}: {rating}/5")
    
    print(f"💬 Review: {review_text[:300]}{'...' if len(review_text) > 300 else ''}")
    print(f"👍 Helpful: {helpful_section}")
    print("-" * 80)

driver.quit()
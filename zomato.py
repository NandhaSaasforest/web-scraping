from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.zomato.com/foodbeezrestaurant/reviews"  # Replace with actual Zomato URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.sc-nUItV"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "div.sc-nUItV")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Reviewer name
        reviewer_name = review.find_element(By.CSS_SELECTOR, "p.sc-1hez2tp-0.sc-lenlpJ").text
    except:
        reviewer_name = "Anonymous"

    try:
        # Reviewer stats (reviews and followers)
        reviewer_stats = review.find_element(By.CSS_SELECTOR, "section.sc-hPZeXZ").text
    except:
        reviewer_stats = "N/A"

    try:
        # Rating number
        rating_number = review.find_element(By.CSS_SELECTOR, "div.sc-1q7bklc-1").text
    except:
        rating_number = "N/A"

    try:
        # Rating type (color indicates rating level)
        rating_element = review.find_element(By.CSS_SELECTOR, "div.sc-1q7bklc-10")
        rating_color = rating_element.get_attribute("color")
        # Map color to rating quality
        if rating_color == "#0E5020":  # Green for good ratings
            rating_quality = "Good"
        elif rating_color == "#E86C37":  # Orange for poor ratings
            rating_quality = "Poor"
        else:
            rating_quality = "Average"
    except:
        rating_quality = "N/A"

    try:
        # Review type (DINING/DELIVERY)
        review_type = review.find_element(By.CSS_SELECTOR, "div.sc-1q7bklc-9").text
    except:
        review_type = "N/A"

    try:
        # Review date
        review_date = review.find_element(By.CSS_SELECTOR, "p.time-stamp").text
    except:
        review_date = "Unknown date"

    try:
        # Review sentiment (POSITIVE/NEGATIVE)
        sentiment_element = review.find_element(By.CSS_SELECTOR, "div.sc-gOCRIc, div.sc-jUiVId")
        sentiment = sentiment_element.text
    except:
        sentiment = "Neutral"

    try:
        # Food tags
        food_tags = []
        tag_elements = review.find_elements(By.CSS_SELECTOR, "span.sc-kIXKos p")
        for tag in tag_elements:
            food_tags.append(tag.text)
    except:
        food_tags = []

    try:
        # Review text
        review_text = review.find_element(By.CSS_SELECTOR, "p.sc-hfLElm").text.strip()
    except:
        review_text = "No review text"

    try:
        # Engagement stats (helpful votes, comments)
        engagement_stats = review.find_element(By.CSS_SELECTOR, "section.sc-jkPxnQ p").text
    except:
        engagement_stats = "N/A"

    try:
        # Reviewer profile image
        profile_img = review.find_element(By.CSS_SELECTOR, "img.sc-s1isp7-5").get_attribute("src")
    except:
        profile_img = "No image"

    print(f"\n🍽️  Review #{idx}")
    print(f"👤 Reviewer: {reviewer_name}")
    print(f"📊 Stats: {reviewer_stats}")
    print(f"⭐ Rating: {rating_number}/5 ({rating_quality})")
    print(f"📝 Type: {review_type}")
    print(f"📅 Date: {review_date}")
    print(f"😊 Sentiment: {sentiment}")
    
    if food_tags:
        print(f"🏷️  Food Tags: {', '.join(food_tags)}")
    
    print(f"💬 Review: {review_text[:300]}{'...' if len(review_text) > 300 else ''}")
    print(f"📈 Engagement: {engagement_stats}")
    print(f"🖼️  Profile Image: {profile_img[:50]}...")
    print("-" * 80)

driver.quit()
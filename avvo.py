from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.avvo.com/attorneys/90503-ca-james-shields-312867.html#reviews"  # Replace with actual URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.client-review"))
)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "div.client-review")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Star rating (count yellow stars)
        yellow_stars = len(review.find_elements(By.CSS_SELECTOR, "i.icon-star-yellow"))
        star_rating = f"{yellow_stars}/5"
    except:
        star_rating = "N/A"

    try:
        # Reviewer name and date
        header_text = review.find_element(By.CSS_SELECTOR, ".client-review-header p").text
        # Parse the header text
        if "Posted by" in header_text:
            parts = header_text.split("|")
            reviewer_name = parts[0].replace("Posted by", "").strip()
            review_date = parts[1].strip() if len(parts) > 1 else "Unknown date"
            review_type = parts[2].strip() if len(parts) > 2 else "Unknown type"
        else:
            reviewer_name = "Anonymous"
            review_date = "Unknown date"
            review_type = "Unknown type"
    except:
        reviewer_name = "Anonymous"
        review_date = "Unknown date"
        review_type = "Unknown type"

    try:
        # Review title
        review_title = review.find_element(By.CSS_SELECTOR, "h4").text.strip()
    except:
        review_title = "No title"

    try:
        # Check if review is expandable and click to expand if needed
        toggle_checkbox = review.find_element(By.CSS_SELECTOR, "input.toggle-review-input")
        review_id = toggle_checkbox.get_attribute("id")
        
        # Check if review is currently collapsed (ellipsis visible)
        ellipsis = review.find_element(By.CSS_SELECTOR, ".client-review-ellipsis")
        is_collapsed = "show-ellipsis" in ellipsis.get_attribute("class")
        
        if is_collapsed:
            # Click the "See Full Review" button to expand
            see_full_button = review.find_element(By.CSS_SELECTOR, "label.toggle-review")
            driver.execute_script("arguments[0].click();", see_full_button)
            time.sleep(1)  # Wait for expansion animation
    except:
        pass  # Review might not be expandable

    try:
        # Extract full review text
        review_content = review.find_element(By.CSS_SELECTOR, ".client-review-content")
        
        # Get all text from spans within the review content
        review_spans = review_content.find_elements(By.CSS_SELECTOR, "span")
        review_text_parts = []
        
        for span in review_spans:
            text = span.text.strip()
            if text and text != "...":
                review_text_parts.append(text)
        
        full_review_text = " ".join(review_text_parts)
        
    except:
        full_review_text = "No review text available"

    try:
        # Tooltip information (consultation type)
        tooltip_text = review.find_element(By.CSS_SELECTOR, ".tooltiptext").text
    except:
        tooltip_text = "N/A"

    try:
        # Review ID from checkbox
        review_id = toggle_checkbox.get_attribute("id").replace("toggle-review", "")
    except:
        review_id = "N/A"

    print(f"\n⚖️  Review #{idx}")
    print(f"🆔 Review ID: {review_id}")
    print(f"⭐ Rating: {star_rating}")
    print(f"👤 Reviewer: {reviewer_name}")
    print(f"📅 Date: {review_date}")
    print(f"📋 Type: {review_type}")
    print(f"💡 Consultation: {tooltip_text}")
    print(f"📝 Title: {review_title}")
    print(f"💬 Review: {full_review_text[:300]}{'...' if len(full_review_text) > 300 else ''}")
    print("-" * 80)

driver.quit()
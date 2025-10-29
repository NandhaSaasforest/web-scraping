# Not working. Captcha issue
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.g2.com/products/gong/reviews#reviews"  # Replace with actual G2 URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div[data-poison] article"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "div[data-poison] article")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Reviewer name
        reviewer_name = review.find_element(By.CSS_SELECTOR, "[itemprop='author'] [itemprop='name']").get_attribute("content")
    except:
        try:
            reviewer_name = review.find_element(By.CSS_SELECTOR, "[itemprop='author'] .elv-font-bold").text
        except:
            reviewer_name = "Anonymous"

    try:
        # Reviewer title and company size
        reviewer_title = review.find_element(By.CSS_SELECTOR, ".elv-text-subtle:first-of-type").text
    except:
        reviewer_title = "N/A"

    try:
        # Company size
        company_size = review.find_element(By.CSS_SELECTOR, ".elv-text-subtle:nth-of-type(2)").text
    except:
        company_size = "N/A"

    try:
        # Review date
        review_date = review.find_element(By.CSS_SELECTOR, "label.elv-px-1").text
    except:
        review_date = "Unknown date"

    try:
        # Rating value
        rating_value = review.find_element(By.CSS_SELECTOR, "[itemprop='ratingValue']").get_attribute("content")
    except:
        rating_value = "N/A"

    try:
        # Star rating (count filled stars by color)
        filled_stars = len(review.find_elements(By.CSS_SELECTOR, "svg path[fill='#FF492C']"))
        partial_stars = len(review.find_elements(By.CSS_SELECTOR, "svg path[fill='#DFDFE2']"))
        total_stars = filled_stars + partial_stars
        star_rating = f"{filled_stars + (partial_stars * 0.5)}/{total_stars}"
    except:
        star_rating = "N/A"

    try:
        # Displayed rating text
        displayed_rating = review.find_element(By.CSS_SELECTOR, "label.elv-font-semibold").text
    except:
        displayed_rating = "N/A"

    try:
        # Review title
        review_title = review.find_element(By.CSS_SELECTOR, "[itemprop='name'] .elv-font-bold").text
    except:
        review_title = "No title"

    try:
        # What they like (pros)
        likes_section = review.find_element(By.XPATH, ".//section[contains(., 'What do you like best')]")
        likes_text = likes_section.find_element(By.XPATH, "following-sibling::p[1]").text
    except:
        likes_text = "N/A"

    try:
        # What they dislike (cons)
        dislikes_section = review.find_element(By.XPATH, ".//section[contains(., 'What do you dislike')]")
        dislikes_text = dislikes_section.find_element(By.XPATH, "following-sibling::p[1]").text
    except:
        dislikes_text = "N/A"

    try:
        # Problems solved (benefits)
        problems_section = review.find_element(By.XPATH, ".//section[contains(., 'What problems is')]")
        problems_text = problems_section.find_element(By.XPATH, "following-sibling::p[1]").text
    except:
        problems_text = "N/A"

    try:
        # Reviewer badges
        badges = []
        badge_elements = review.find_elements(By.CSS_SELECTOR, "span.elv-max-h-6 label")
        for badge in badge_elements:
            badges.append(badge.text)
    except:
        badges = []

    try:
        # Reviewer profile image
        profile_img = review.find_element(By.CSS_SELECTOR, "img.avatar__user-image").get_attribute("src")
    except:
        profile_img = "N/A"

    try:
        # Review ID from data attributes
        review_id_element = review.find_element(By.CSS_SELECTOR, "[data-connection-badge-review-id]")
        review_id = review_id_element.get_attribute("data-connection-badge-review-id")
    except:
        review_id = "N/A"

    print(f"\n💻 Review #{idx}")
    print(f"🆔 Review ID: {review_id}")
    print(f"👤 Reviewer: {reviewer_name}")
    print(f"💼 Title: {reviewer_title}")
    print(f"🏢 Company: {company_size}")
    print(f"📅 Date: {review_date}")
    print(f"⭐ Rating: {rating_value}/5 ({star_rating} stars)")
    print(f"📊 Displayed: {displayed_rating}")
    print(f"📝 Title: {review_title}")
    print(f"✅ What they like: {likes_text[:200]}...")
    print(f"❌ What they dislike: {dislikes_text[:200]}...")
    if problems_text != "N/A":
        print(f"🎯 Problems solved: {problems_text[:200]}...")
    print(f"🏷️  Badges: {', '.join(badges)}")
    print(f"🖼️  Profile Image: {profile_img[:50]}...")
    print("-" * 80)

driver.quit()
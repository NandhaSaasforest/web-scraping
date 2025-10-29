from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.ratemds.com/doctor-ratings/dr-kuruvilla-mathew-toronto-on-ca/"
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.rating"))
)

# Scroll to load more reviews (optional)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 2)")
time.sleep(3)

# Find all review elements using the new selector
reviews = driver.find_elements(By.CSS_SELECTOR, "div.rating")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Overall rating from star-rating title
        overall_rating = review.find_element(By.CSS_SELECTOR, ".star-rating").get_attribute("title")
    except:
        overall_rating = "N/A"

    try:
        # Individual category ratings
        staff_rating = review.find_element(By.CSS_SELECTOR, ".rating-number.Staff .value").text
    except:
        staff_rating = "N/A"

    try:
        punctuality_rating = review.find_element(By.CSS_SELECTOR, ".rating-number.Punctuality .value").text
    except:
        punctuality_rating = "N/A"

    try:
        helpfulness_rating = review.find_element(By.CSS_SELECTOR, ".rating-number.Helpfulness .value").text
    except:
        helpfulness_rating = "N/A"

    try:
        knowledge_rating = review.find_element(By.CSS_SELECTOR, ".rating-number.Knowledge .value").text
    except:
        knowledge_rating = "N/A"

    try:
        # Review text/body
        body = review.find_element(By.CSS_SELECTOR, ".rating-comment-body p").text.strip()
    except:
        body = "No review text"

    try:
        # Review date
        date = review.find_element(By.CSS_SELECTOR, ".rating-comment-created span").text.strip()
    except:
        date = "Unknown date"

    try:
        # Helpful votes count
        helpful_votes = review.find_element(By.CSS_SELECTOR, ".voteCount").text.strip()
    except:
        helpful_votes = "0"

    print(f"\n📝 Review #{idx}")
    print(f"⭐ Overall Rating: {overall_rating}")
    print(f"👥 Staff: {staff_rating}/5")
    print(f"⏰ Punctuality: {punctuality_rating}/5")
    print(f"💡 Helpfulness: {helpfulness_rating}/5")
    print(f"🎓 Knowledge: {knowledge_rating}/5")
    print(f"📅 Date: {date}")
    print(f"👍 Helpful Votes: {helpful_votes}")
    print(f"💬 Review: {body[:300]}{'...' if len(body) > 300 else ''}")
    print("-" * 80)

driver.quit()
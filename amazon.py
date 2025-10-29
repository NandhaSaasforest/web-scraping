from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.amazon.in/One94Store-3D-Crystal-Moon-Lamp/dp/B0DN1R1XK3/?_encoding=UTF8&pd_rd_w=KR2yS&content-id=amzn1.sym.5c71aec9-f305-470c-a5ee-954c638d1aa3&pf_rd_p=5c71aec9-f305-470c-a5ee-954c638d1aa3&pf_rd_r=93YXYYMVEJECFN731HH2&pd_rd_wg=1qVLV&pd_rd_r=a8c37f21-32df-4952-bb11-c0555bd2be06&ref_=pd_hp_d_btf_PB&th=1"
driver.get(url)

# Scroll a bit to load reviews (Amazon lazy loads them)
driver.execute_script("window.scrollTo(0, document.body.scrollHeight/3)")
time.sleep(2)

# Wait for reviews section
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "li[data-hook='review']"))
)

# Find all review blocks
reviews = driver.find_elements(By.CSS_SELECTOR, "li[data-hook='review']")
print(f"✅ Found {len(reviews)} reviews")

# Loop through only first 5 reviews
for idx, r in enumerate(reviews[:5], 1):
    try:
        reviewer = r.find_element(By.CSS_SELECTOR, ".a-profile-name").text
    except:
        reviewer = "Anonymous"

    try:
        rating = r.find_element(By.CSS_SELECTOR, "i[data-hook='review-star-rating'] span").text
    except:
        rating = "N/A"

    try:
        title = r.find_element(By.CSS_SELECTOR, "a[data-hook='review-title'] span").text
    except:
        title = "No title"

    try:
        date = r.find_element(By.CSS_SELECTOR, "span[data-hook='review-date']").text
    except:
        date = "Unknown date"

    # Try to expand "Read more"
    try:
        read_more = r.find_element(By.CSS_SELECTOR, "a[data-hook='expand-collapse-read-more-less']")
        driver.execute_script("arguments[0].click();", read_more)
        time.sleep(1)
    except:
        pass

    try:
        body = r.find_element(By.CSS_SELECTOR, "span[data-hook='review-body']").text
    except:
        body = "No review text"

    print(f"\n📝 Review #{idx}")
    print(f"👤 Reviewer: {reviewer}")
    print(f"⭐ Rating: {rating}")
    print(f"📅 Date: {date}")
    print(f"🏷️ Title: {title}")
    print(f"💬 Review: {body[:300]}...")

driver.quit()

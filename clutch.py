# Clutch is working and the content is being fetched but there are some complications in finding correct class to scrap content 
# If we find out correct class names and id's, I think it'll work fine
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://clutch.co/profile/edvantis#reviews"  # Replace with actual Clutch URL
driver.get(url)

# Wait for reviews to load
WebDriverWait(driver, 15).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "article.profile-review"))
)

# Find all review elements
reviews = driver.find_elements(By.CSS_SELECTOR, "article.profile-review")
print(f"✅ Found {len(reviews)} reviews")

# Loop through first 5 reviews
for idx, review in enumerate(reviews[:5], 1):
    try:
        # Review ID
        review_id = review.get_attribute("data-review-id")
    except:
        review_id = "N/A"

    try:
        # Review title
        review_title = review.find_element(By.CSS_SELECTOR, ".profile-review__header h3").text.strip()
    except:
        review_title = "No title"

    try:
        # Featured status
        is_featured = "Featured Review" in review.text
        featured_status = "Featured" if is_featured else "Regular"
    except:
        featured_status = "Unknown"

    try:
        # Overall rating
        overall_rating = review.find_element(By.CSS_SELECTOR, ".sg-rating__number").text.strip()
    except:
        overall_rating = "N/A"

    try:
        # Project data
        services = []
        service_elements = review.find_elements(By.CSS_SELECTOR, ".profile-review__data-item")
        for service in service_elements:
            if service.is_displayed():
                services.append(service.text.strip())
        
        # Click "Show more" for services if available
        try:
            show_more_btn = review.find_element(By.CSS_SELECTOR, ".profile-review__data-show-more")
            if show_more_btn.is_displayed():
                driver.execute_script("arguments[0].click();", show_more_btn)
                time.sleep(1)
                # Re-fetch services after expansion
                service_elements = review.find_elements(By.CSS_SELECTOR, ".profile-review__data-item")
                services = [service.text.strip() for service in service_elements if service.text.strip()]
        except:
            pass

    except:
        services = []

    try:
        # Project size and duration
        data_items = review.find_elements(By.CSS_SELECTOR, ".data--item")
        project_size = "N/A"
        project_duration = "N/A"
        
        for item in data_items:
            text = item.text
            if "$" in text:
                project_size = text
            elif "Jan." in text or "Feb." in text or "Mar." in text or "Apr." in text or "May" in text or "Jun." in text or "Jul." in text or "Aug." in text or "Sep." in text or "Oct." in text or "Nov." in text or "Dec." in text:
                project_duration = text
    except:
        project_size = "N/A"
        project_duration = "N/A"

    try:
        # Rating metrics
        metrics = {}
        metric_elements = review.find_elements(By.CSS_SELECTOR, ".profile-review__rating-metrics dl")
        for metric in metric_elements:
            try:
                label = metric.find_element(By.CSS_SELECTOR, "dt").text.strip()
                value = metric.find_element(By.CSS_SELECTOR, "dd").text.strip()
                metrics[label] = value
            except:
                continue
    except:
        metrics = {}

    try:
        # Main quote
        quote = review.find_element(By.CSS_SELECTOR, ".profile-review__quote p").text.strip('"')
    except:
        quote = "No quote"

    try:
        # Review date
        review_date = review.find_element(By.CSS_SELECTOR, ".profile-review__date").text.strip()
    except:
        review_date = "Unknown date"

    try:
        # Reviewer information
        reviewer_name = review.find_element(By.CSS_SELECTOR, ".reviewer_card--name").text.strip()
        reviewer_position = review.find_element(By.CSS_SELECTOR, ".reviewer_position").text.strip()
    except:
        reviewer_name = "Anonymous"
        reviewer_position = "N/A"

    try:
        # Reviewer details
        reviewer_details = {}
        detail_items = review.find_elements(By.CSS_SELECTOR, ".reviewer_list--item")
        for item in detail_items:
            try:
                title = item.find_element(By.CSS_SELECTOR, ".sg-text__title").text.strip()
                reviewer_details[title] = title
            except:
                continue
    except:
        reviewer_details = {}

    try:
        # Verification status
        is_verified = "Verified" in review.text
        verification_status = "Verified" if is_verified else "Not Verified"
    except:
        verification_status = "Unknown"

    try:
        # Summary and feedback
        summary = review.find_element(By.CSS_SELECTOR, ".profile-review__summary").text.strip()
    except:
        summary = "No summary"

    try:
        # Feedback
        feedback = review.find_element(By.CSS_SELECTOR, ".profile-review__feedback").text.strip()
    except:
        feedback = "No feedback"

    # Expand to get detailed sections if available
    detailed_sections = {}
    try:
        show_more_btn = review.find_element(By.CSS_SELECTOR, ".profile-review__button--main")
        if show_more_btn.is_displayed():
            driver.execute_script("arguments[0].click();", show_more_btn)
            time.sleep(2)
            
            # Extract detailed sections
            sections = review.find_elements(By.CSS_SELECTOR, ".profile-review__extra-section")
            for section in sections:
                try:
                    section_id = section.get_attribute("id")
                    section_title = section.find_element(By.CSS_SELECTOR, ".profile-review__extra-title").text.strip()
                    section_content = section.text.replace(section_title, "").strip()
                    detailed_sections[section_title] = section_content
                except:
                    continue
    except:
        pass

    print(f"\n🏆 REVIEW #{idx} - {featured_status}")
    print(f"🆔 Review ID: {review_id}")
    print(f"📝 Title: {review_title}")
    print(f"⭐ Overall Rating: {overall_rating}/5")
    print(f"📅 Date: {review_date}")
    print(f"✅ Verification: {verification_status}")
    
    print(f"\n👤 REVIEWER INFO:")
    print(f"   Name: {reviewer_name}")
    print(f"   Position: {reviewer_position}")
    for detail in reviewer_details.values():
        print(f"   • {detail}")
    
    print(f"\n💼 PROJECT DETAILS:")
    print(f"   Services: {', '.join(services)}")
    print(f"   Project Size: {project_size}")
    print(f"   Duration: {project_duration}")
    
    print(f"\n📊 RATING METRICS:")
    for metric, value in metrics.items():
        print(f"   {metric}: {value}/5")
    
    print(f"\n💬 QUOTE: \"{quote}\"")
    print(f"\n📋 SUMMARY: {summary[:200]}...")
    print(f"\n📈 FEEDBACK: {feedback[:200]}...")
    
    if detailed_sections:
        print(f"\n🔍 DETAILED SECTIONS:")
        for section_title, content in detailed_sections.items():
            print(f"   {section_title}: {content[:150]}...")
    
    print("-" * 80)

driver.quit()
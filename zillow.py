# Not working. Captcha Issue
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.zillow.com/apartments/staten-island-ny/seaview-apartments/CkNFdG/"
driver.get(url)

# Wait for page to load
WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "[data-test-id]"))
)

def extract_features_by_test_id(test_id):
    """Extract features from a specific data-test-id section"""
    try:
        section = driver.find_element(By.CSS_SELECTOR, f"[data-test-id='{test_id}']")
        features = []
        
        # Extract all features from list items
        feature_items = section.find_elements(By.CSS_SELECTOR, "li.ListItem-c11n-8-109-3__sc-13rwu5a-0")
        for item in feature_items:
            feature_text = item.find_element(By.CSS_SELECTOR, "span.Text-c11n-8-109-3__sc-aiai24-0").text
            features.append(feature_text)
            
        return features
    except Exception as e:
        print(f"❌ Could not extract from {test_id}: {e}")
        return []

# Extract special features
special_features = extract_features_by_test_id('specialFeatures')
print(f"🏠 SPECIAL FEATURES ({len(special_features)} items):")
for feature in special_features:
    print(f"   ✓ {feature}")

# You can also extract from other sections if they exist
common_sections = [
    'specialFeatures',
    'amenities', 
    'appliances',
    'parking',
    'petPolicy'
]

for section in common_sections:
    features = extract_features_by_test_id(section)
    if features:
        print(f"\n📋 {section.upper()} ({len(features)} items):")
        for feature in features:
            print(f"   • {feature}")

driver.quit()
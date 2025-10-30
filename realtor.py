# Working but have one issue. The page keeps loading, and only when I cancel the loading, the content is being fetched
# It also returns some error after manually stop the loading in page
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.realtor.com/rentals/details/2222-Rio-Grande-St_Austin_TX_78705_M87978-36764"  # Replace with actual URL
driver.get(url)

# Wait for features section to load
WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.XPATH, "//h3[contains(text(), 'Features')]"))
)

def extract_all_features():
    """Extract all features from the features section"""
    all_features = []
    
    try:
        # Find the main features container
        features_container = driver.find_element(By.XPATH, "//h3[contains(text(), 'Features')]/following-sibling::div[1]")
        
        # Extract Community Features section title
        try:
            community_title = features_container.find_element(By.CSS_SELECTOR, "h4.eyTzSb").text
            print(f"📋 {community_title}:")
        except:
            print("📋 Features:")
        
        # Extract features from the first visible list
        try:
            first_list = features_container.find_element(By.CSS_SELECTOR, "ul.fpkPFx")
            first_features = first_list.find_elements(By.CSS_SELECTOR, "li.eVrtPU")
            for feature in first_features:
                feature_text = feature.text.strip()
                if feature_text:
                    all_features.append(feature_text)
                    print(f"   • {feature_text}")
        except Exception as e:
            print(f"   Could not extract first feature list: {e}")
        
        # Check if there's a "See more" section and expand it if needed
        try:
            more_button = driver.find_element(By.CSS_SELECTOR, "button[aria-controls='moreFeatures']")
            button_text = more_button.find_element(By.CSS_SELECTOR, ".button-text").text
            
            # If button says "See more", click to expand
            if "more" in button_text.lower() and "less" not in button_text.lower():
                print(f"\n🔍 Expanding features section...")
                driver.execute_script("arguments[0].click();", more_button)
                time.sleep(2)  # Wait for animation
        except:
            pass  # Button might not exist or already expanded
        
        # Extract features from the expanded "moreFeatures" section
        try:
            more_section = driver.find_element(By.ID, "moreFeatures")
            more_lists = more_section.find_elements(By.CSS_SELECTOR, "ul.fpkPFx")
            
            for more_list in more_lists:
                more_features = more_list.find_elements(By.CSS_SELECTOR, "li.eVrtPU")
                for feature in more_features:
                    feature_text = feature.text.strip()
                    if feature_text and feature_text not in all_features:
                        all_features.append(feature_text)
                        print(f"   • {feature_text}")
        except Exception as e:
            print(f"   No additional features section found: {e}")
            
    except Exception as e:
        print(f"❌ Error extracting features: {e}")
    
    return all_features

# Extract all features
print("🏠 PROPERTY FEATURES")
print("=" * 50)

features = extract_all_features()

print(f"\n📊 SUMMARY:")
print(f"   Total features found: {len(features)}")
print(f"   Features list: {features}")

# Categorize features (optional)
def categorize_features(features_list):
    """Categorize features into groups"""
    categories = {
        'Internet & Technology': [],
        'Maintenance & Services': [],
        'Pet Policy': [],
        'Community Amenities': [],
        'Other Features': []
    }
    
    for feature in features_list:
        feature_lower = feature.lower()
        
        if any(word in feature_lower for word in ['internet', 'wireless', 'wifi', 'online']):
            categories['Internet & Technology'].append(feature)
        elif any(word in feature_lower for word in ['maintenance', 'housekeeping', 'portal', 'payment']):
            categories['Maintenance & Services'].append(feature)
        elif any(word in feature_lower for word in ['dog', 'cat', 'pet']):
            categories['Pet Policy'].append(feature)
        elif any(word in feature_lower for word in ['24 hours', 'community', 'roommate', 'smart']):
            categories['Community Amenities'].append(feature)
        else:
            categories['Other Features'].append(feature)
    
    return categories

# Display categorized features
categorized = categorize_features(features)
print(f"\n🎯 CATEGORIZED FEATURES:")
for category, items in categorized.items():
    if items:
        print(f"\n   {category}:")
        for item in items:
            print(f"     • {item}")

driver.quit()
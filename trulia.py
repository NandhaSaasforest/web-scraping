from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Launch Chrome
driver = webdriver.Chrome()

url = "https://www.trulia.com/home/1323-holly-ln-ne-atlanta-ga-30329-14542432"  # Replace with actual Trulia URL
driver.get(url)

# Wait for property features to load
WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "div.grid.grid--spacing_tight"))
)

def extract_property_features():
    """Extract all property features from Trulia listing"""
    features = {}
    
    try:
        # Find all feature cells - using simpler selector
        feature_cells = driver.find_elements(By.CSS_SELECTOR, "div.cell.w_100\\%")
        
        for cell in feature_cells:
            try:
                # Extract feature category and value with more robust selectors
                category_element = cell.find_element(By.CSS_SELECTOR, "div.w_35\\% .d_block")
                value_element = cell.find_element(By.CSS_SELECTOR, "div.w_65\\% .fw_bold")
                
                category = category_element.text.strip()
                value = value_element.text.strip()
                
                # Extract icon type from image src
                try:
                    icon_element = cell.find_element(By.CSS_SELECTOR, "img.image")
                    icon_src = icon_element.get_attribute("src")
                    # Extract feature type from URL
                    if "features/" in icon_src:
                        icon_type = icon_src.split("features/")[1].replace(".svg", "")
                    else:
                        icon_type = "unknown"
                except:
                    icon_type = "unknown"
                
                features[category] = {
                    'value': value,
                    'icon_type': icon_type
                }
                
            except Exception as e:
                print(f"⚠️  Could not extract feature from cell: {e}")
                continue
                
    except Exception as e:
        print(f"❌ Error extracting property features: {e}")
    
    return features

# Alternative method with simpler selectors
def extract_property_features_simple():
    """Simplified extraction method"""
    features = {}
    
    try:
        # Find all media blocks directly
        media_blocks = driver.find_elements(By.CSS_SELECTOR, "div.media-block")
        
        for block in media_blocks:
            try:
                # Find category and value using XPath for more reliability
                category_element = block.find_element(By.XPATH, ".//div[contains(@class, 'w_35%')]//div[contains(@class, 'd_block')]")
                value_element = block.find_element(By.XPATH, ".//div[contains(@class, 'w_65%')]//div[contains(@class, 'fw_bold')]")
                
                category = category_element.text.strip()
                value = value_element.text.strip()
                
                features[category] = value
                
            except Exception as e:
                continue
                
    except Exception as e:
        print(f"❌ Error in simple extraction: {e}")
    
    return features

# Extract property features using simple method
print("🏠 TRULIA PROPERTY FEATURES")
print("=" * 50)

property_features = extract_property_features_simple()

if not property_features:
    print("Trying alternative extraction method...")
    # Try the original method with fixed selectors
    property_features = extract_property_features()

# Display features
if property_features:
    for category, value in property_features.items():
        if isinstance(value, dict):
            print(f"📊 {category}: {value['value']}")
        else:
            print(f"📊 {category}: {value}")
    
    print(f"\n📈 SUMMARY:")
    print(f"   Total features found: {len(property_features)}")
    
    # Count features with actual info
    if isinstance(list(property_features.values())[0], dict):
        features_with_info = len([f for f in property_features.values() if f['value'] != 'No Info'])
        features_without_info = len([f for f in property_features.values() if f['value'] == 'No Info'])
    else:
        features_with_info = len([f for f in property_features.values() if f != 'No Info'])
        features_without_info = len([f for f in property_features.values() if f == 'No Info'])
    
    print(f"   Features with info: {features_with_info}")
    print(f"   Features without info: {features_without_info}")
else:
    print("❌ No features found. Trying debug approach...")
    
    # Debug: List all available elements
    try:
        all_divs = driver.find_elements(By.CSS_SELECTOR, "div.d_block")
        print(f"Found {len(all_divs)} elements with class 'd_block':")
        for div in all_divs:
            print(f"  - {div.text}")
    except Exception as e:
        print(f"Debug failed: {e}")

driver.quit()
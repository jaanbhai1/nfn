import telebot
import random
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import os
import json
import base64

# Bot Token
BOT_TOKEN = "8088093715:AAFcwS4c2VrcKjQDV43yxpMHGUFi_NI_STQ"
bot = telebot.TeleBot(BOT_TOKEN)

# User sessions store
user_sessions = {}

# User Agents Database
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) ApplbetweeneWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Edge/120.0.0.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (iPad; CPU OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36"
]

class GitHubStealthCreator:
    def __init__(self):
        self.driver = None
        self.current_proxy = None
    
    def send_log(self, chat_id, message):
        """Send real-time log to user"""
        try:
            bot.send_message(chat_id, f"📝 {message}")
            print(f"📝 [{chat_id}] {message}")
        except:
            print(f"📝 [{chat_id}] {message}")
    
    def get_random_user_agent(self):
        """Get random user agent"""
        return random.choice(USER_AGENTS)
    
    def setup_driver(self, chat_id=None):
        """Reliable driver setup with proxy and user agent - IMPROVED"""
        try:
            if chat_id:
                self.send_log(chat_id, "🚀 Setting up ChromeDriver with stealth features...")
            
            chrome_options = Options()
            chrome_options.add_argument("--headless=new")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--window-size=1920,1080")
            
            # IMPROVED STEALTH SETTINGS
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            # INCOGNITO MODE
            chrome_options.add_argument("--incognito")
            
            # Random User Agent
            user_agent = self.get_random_user_agent()
            chrome_options.add_argument(f"--user-agent={user_agent}")
            
            # ADDITIONAL STEALTH ARGUMENTS
            chrome_options.add_argument("--disable-extensions")
            chrome_options.add_argument("--disable-plugins")
            chrome_options.add_argument("--disable-images")  # Faster loading
            chrome_options.add_argument("--no-default-browser-check")
            chrome_options.add_argument("--no-first-run")
            
            # Use webdriver-manager for automatic ChromeDriver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            
            # ENHANCED STEALTH SCRIPTS
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            self.driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => [1, 2, 3, 4, 5]})")
            self.driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})")
            
            if chat_id:
                self.send_log(chat_id, f"✅ ChromeDriver setup successful! User Agent: {user_agent[:50]}...")
                self.send_log(chat_id, "🕵️ **Incognito Mode: ACTIVATED** - No cookies/cache tracking")
            return True
            
        except Exception as e:
            if chat_id:
                self.send_log(chat_id, f"❌ Driver setup failed: {str(e)}")
            return False
    
    def find_element_safe(self, by, value, timeout=20):
        """Safely find element"""
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
        except:
            return None
    
    def find_clickable_safe(self, by, value, timeout=20):
        """Safely find clickable element"""
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable((by, value))
            )
        except:
            return None
    
    def human_type(self, element, text):
        """Human-like typing"""
        try:
            element.clear()
            for char in text:
                element.send_keys(char)
                time.sleep(random.uniform(0.05, 0.1))
            return True
        except:
            try:
                element.send_keys(text)
                return True
            except:
                return False
    
    def generate_human_username(self):
        """Generate human-like username without underscore"""
        first_names = ["AlexDeim", "SamKran", "JordanDeny", "TaylorMamk", "Caseytopp", "MorganShark", "RileyKel", "Averymerru", "Quinnyunn", "Bladarkkke", 
                      "Chris", "Dylan", "Jamie", "Kelly", "Pat", "Robin", "Shawn", "Terry", "Jesse", "Dakota"]
        last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Miller", "Davis", "Garcia", "Rodriguez", "Wilson",
                     "Martinez", "Anderson", "Thomas", "Jackson", "White", "Harris", "Martin", "Thompson", "Moore", "Clark"]
        
        # Random number between 10-999
        numbers = random.randint(10, 999)
        
        # Combination options without underscore
        combinations = [
            f"{random.choice(first_names)}{random.choice(last_names)}{numbers}",
            f"{random.choice(first_names)}{numbers}",
            f"{random.choice(last_names)}{numbers}",
            f"{random.choice(first_names)}{random.choice(last_names)}{random.randint(100, 999)}",
            f"{random.choice(first_names).lower()}{random.choice(last_names).lower()}{numbers}",
            f"{random.choice(first_names)}{random.choice(['Tech', 'Dev', 'Code', 'Pro', 'Hub', 'Labs'])}{numbers}"
        ]
        
        return random.choice(combinations)

    def auto_login_and_create_token(self, chat_id, username, password, email):
        """Automatically login and create personal access token - IMPROVED"""
        try:
            self.send_log(chat_id, "🔐 Starting automatic login and token creation...")
            
            # Step 1: Navigate to login page
            self.driver.get("https://github.com/login")
            time.sleep(3)
            
            # Step 2: Enter login credentials
            login_field = self.find_element_safe(By.ID, "login_field")
            password_field = self.find_element_safe(By.ID, "password")
            
            if not login_field or not password_field:
                self.send_log(chat_id, "❌ Login fields not found")
                return None
            
            self.human_type(login_field, email)
            self.human_type(password_field, password)
            
            # Step 3: Click sign in button
            signin_btn = self.find_clickable_safe(By.NAME, "commit")
            if signin_btn:
                signin_btn.click()
                self.send_log(chat_id, "✅ Login credentials submitted")
                time.sleep(5)
                
                # Check if login successful
                current_url = self.driver.current_url
                if "github.com" in current_url and "login" not in current_url:
                    self.send_log(chat_id, "✅ Login successful!")
                    
                    # Step 4: Navigate to token creation page
                    self.send_log(chat_id, "🔗 Navigating to token creation page...")
                    self.driver.get("https://github.com/settings/tokens/new")
                    time.sleep(5)
                    
                    # Step 5: Fill token details
                    token_note = f"AutoToken_{username}_{int(time.time())}"
                    note_field = self.find_element_safe(By.ID, "oauth_access_description")
                    if note_field:
                        self.human_type(note_field, token_note)
                        self.send_log(chat_id, f"✅ Token note set: {token_note}")
                    else:
                        self.send_log(chat_id, "❌ Token note field not found")
                        return None
                    
                    # Step 6: SELECT ALL SPECIFIC SCOPES - MANUAL SELECTION
                    self.send_log(chat_id, "🔒 Selecting all required scopes manually...")

                    # WAIT FOR SCOPES TO LOAD
                    time.sleep(3)

                    # MANUALLY SELECT EACH SCOPE BY THEIR SPECIFIC IDs/VALUES
                    scope_configs = [
                        {"name": "repo", "selectors": ["//input[@value='repo']", "//input[@name='scopes' and @value='repo']"]},
                        {"name": "workflow", "selectors": ["//input[@value='workflow']", "//input[contains(@value, 'workflow')]"]},
                        {"name": "write:packages", "selectors": ["//input[@value='write:packages']", "//input[contains(@value, 'packages')]"]},
                        {"name": "delete:packages", "selectors": ["//input[@value='delete:packages']"]},
                        {"name": "admin:org", "selectors": ["//input[@value='admin:org']", "//input[contains(@value, 'admin:org')]"]},
                        {"name": "admin:public_key", "selectors": ["//input[@value='admin:public_key']"]},
                        {"name": "admin:org_hook", "selectors": ["//input[@value='admin:org_hook']"]},
                        {"name": "gist", "selectors": ["//input[@value='gist']"]},
                        {"name": "notifications", "selectors": ["//input[@value='notifications']"]},
                        {"name": "user", "selectors": ["//input[@value='user']"]},
                        {"name": "delete_repo", "selectors": ["//input[@value='delete_repo']"]},
                        {"name": "copilot", "selectors": ["//input[@value='copilot']"]},
                        {"name": "codespace", "selectors": ["//input[@value='codespace']"]},
                        {"name": "audit_log", "selectors": ["//input[@value='audit_log']"]},
                        {"name": "admin:enterprise", "selectors": ["//input[@value='admin:enterprise']"]},
                        {"name": "write:discussion", "selectors": ["//input[@value='write:discussion']"]},
                        {"name": "project", "selectors": ["//input[@value='project']"]},
                        {"name": "write:network_configurations", "selectors": ["//input[@value='write:network_configurations']"]},
                        {"name": "admin:gpg_key", "selectors": ["//input[@value='admin:gpg_key']"]},
                        {"name": "admin:ssh_signing_key", "selectors": ["//input[@value='admin:ssh_signing_key']"]}
                    ]

                    scopes_selected = 0
                    for scope in scope_configs:
                        scope_found = False
                        for selector in scope["selectors"]:
                            try:
                                elements = self.driver.find_elements(By.XPATH, selector)
                                for element in elements:
                                    if element.is_displayed() and element.is_enabled():
                                        # Scroll to element
                                        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                                        time.sleep(0.2)
                                        
                                        # Check if not already selected
                                        if not element.is_selected():
                                            self.driver.execute_script("arguments[0].click();", element)
                                            scopes_selected += 1
                                            scope_found = True
                                            self.send_log(chat_id, f"✅ Selected scope: {scope['name']}")
                                            time.sleep(0.3)
                                        break
                                if scope_found:
                                    break
                            except:
                                continue
                        
                        if not scope_found:
                            self.send_log(chat_id, f"⚠️ Scope not found: {scope['name']}")

                    self.send_log(chat_id, f"✅ Total {scopes_selected} scopes selected manually")
                    
                    # Step 7: Generate token
                    self.send_log(chat_id, "🔍 Looking for Generate Token button...")
                    
                    # Try multiple selectors for generate button
                    generate_btn = None
                    generate_selectors = [
                        (By.XPATH, "//button[contains(text(), 'Generate token')]"),
                        (By.XPATH, "//button[contains(., 'Generate token')]"),
                        (By.XPATH, "//input[@type='submit']"),
                        (By.XPATH, "//button[@type='submit']"),
                        (By.XPATH, "//button[contains(@class, 'btn-primary')]"),
                        (By.XPATH, "//button[contains(@data-disable-invalid, 'true')]"),
                        (By.CSS_SELECTOR, "button[type='submit']"),
                        (By.CSS_SELECTOR, "input[type='submit']")
                    ]
                    
                    for by, selector in generate_selectors:
                        generate_btn = self.find_clickable_safe(by, selector, timeout=10)
                        if generate_btn:
                            self.send_log(chat_id, f"✅ Generate button found with: {by}")
                            break
                    
                    if not generate_btn:
                        # Last resort: find any button with generate text
                        all_buttons = self.driver.find_elements(By.TAG_NAME, "button")
                        for btn in all_buttons:
                            if "generate" in btn.text.lower():
                                generate_btn = btn
                                self.send_log(chat_id, f"✅ Found generate button: {btn.text}")
                                break
                    
                    if generate_btn:
                        # Scroll to button
                        self.driver.execute_script("arguments[0].scrollIntoView(true);", generate_btn)
                        time.sleep(1)
                        
                        # Click generate button
                        generate_btn.click()
                        self.send_log(chat_id, "✅ Generate Token button clicked!")
                        time.sleep(8)  # Wait longer for token generation
                        
                        # Step 8: Extract the generated token - MULTIPLE METHODS
                        token_value = None
                        
                        # Method 1: Look for token input field
                        token_field = self.find_element_safe(By.ID, "new-oauth-token")
                        if token_field:
                            token_value = token_field.get_attribute("value")
                            if token_value:
                                self.send_log(chat_id, "✅ Token extracted from input field!")
                        
                        # Method 2: Look for token in code elements
                        if not token_value:
                            try:
                                code_elements = self.driver.find_elements(By.TAG_NAME, "code")
                                for code in code_elements:
                                    text = code.text.strip()
                                    if len(text) == 40 and text.isalnum():  # GitHub tokens are 40 chars
                                        token_value = text
                                        self.send_log(chat_id, "✅ Token extracted from code element!")
                                        break
                            except:
                                pass
                        
                        # Method 3: Look for token in pre elements
                        if not token_value:
                            try:
                                pre_elements = self.driver.find_elements(By.TAG_NAME, "pre")
                                for pre in pre_elements:
                                    text = pre.text.strip()
                                    if len(text) == 40 and text.isalnum():
                                        token_value = text
                                        self.send_log(chat_id, "✅ Token extracted from pre element!")
                                        break
                            except:
                                pass
                        
                        # Method 4: Look for any element containing a 40-char token
                        if not token_value:
                            try:
                                all_elements = self.driver.find_elements(By.XPATH, "//*[contains(text(), 'ghp_')]")
                                for element in all_elements:
                                    text = element.text.strip()
                                    if "ghp_" in text and len(text) >= 40:
                                        # Extract token from text
                                        import re
                                        tokens = re.findall(r'ghp_[a-zA-Z0-9]{36}', text)
                                        if tokens:
                                            token_value = tokens[0]
                                            self.send_log(chat_id, "✅ Token extracted using regex!")
                                            break
                            except:
                                pass
                        
                        if token_value:
                            self.send_log(chat_id, "✅ Personal Access Token created successfully!")
                            return token_value
                        else:
                            self.send_log(chat_id, "❌ Token generated but could not extract it")
                            return None
                    
                    else:
                        self.send_log(chat_id, "❌ Generate Token button not found")
                        return None
                else:
                    self.send_log(chat_id, f"❌ Login failed. Current URL: {current_url}")
                    return None
            else:
                self.send_log(chat_id, "❌ Sign in button not found")
                return None
                
        except Exception as e:
            self.send_log(chat_id, f"❌ Token creation error: {str(e)}")
            return None

    def start_creation(self, email, chat_id):
        """Main account creation function - IMPROVED PAGE LOAD"""
        try:
            self.send_log(chat_id, f"🎯 Starting account creation for: {email}")
            
            # Setup driver
            if not self.setup_driver(chat_id=chat_id):
                return "error: Driver setup failed"
            
            password = "Trending_4792"
            
            # Step 1: Navigate to GitHub signup - IMPROVED LOADING
            self.send_log(chat_id, "📄 Loading GitHub signup page...")
            self.driver.get("https://github.com/signup")
            
            # IMPROVED WAIT FOR PAGE LOAD
            time.sleep(5)
            
            # CHECK IF PAGE LOADED SUCCESSFULLY
            page_title = self.driver.title
            page_url = self.driver.current_url
            self.send_log(chat_id, f"📄 Page Title: {page_title}")
            self.send_log(chat_id, f"🌐 Current URL: {page_url}")
            
            # If redirected to blocked page or captcha
            if "blocked" in page_url.lower() or "captcha" in page_url.lower():
                self.send_log(chat_id, "❌ Proxy blocked by GitHub! Try different proxy.")
                return "error: Proxy blocked by GitHub"
            
            # Step 2: MULTIPLE WAYS TO FIND EMAIL FIELD
            self.send_log(chat_id, "📧 Looking for email field...")
            
            email_field = None
            email_selectors = [
                (By.ID, "email"),
                (By.NAME, "user[email]"),
                (By.CSS_SELECTOR, "input[type='email']"),
                (By.CSS_SELECTOR, "input[name='email']"),
                (By.XPATH, "//input[@id='email']"),
                (By.XPATH, "//input[@type='email']"),
                (By.XPATH, "//input[contains(@name, 'email')]")
            ]
            
            for by, selector in email_selectors:
                email_field = self.find_element_safe(by, selector, timeout=10)
                if email_field:
                    self.send_log(chat_id, f"✅ Email field found with: {by}")
                    break
            
            if not email_field:
                self.send_log(chat_id, "❌ Email field not found after trying all selectors")
                return "error: Could not find email field - Page may not have loaded properly"
            
            # Step 2: Enter email
            self.send_log(chat_id, "📧 Entering email...")
            
            if not self.human_type(email_field, email):
                self.send_log(chat_id, "❌ Failed to type email")
                return "error: Failed to type email"
            
            self.send_log(chat_id, "✅ Email entered")
            time.sleep(1)
            
            # Step 3: Enter password
            self.send_log(chat_id, "🔑 Entering password...")
            password_field = self.find_element_safe(By.ID, "password")
            if not password_field:
                self.send_log(chat_id, "❌ Password field not found")
                return "error: Could not find password field"
            
            if not self.human_type(password_field, password):
                self.send_log(chat_id, "❌ Failed to type password")
                return "error: Failed to type password"
            
            self.send_log(chat_id, "✅ Password entered")
            time.sleep(1)
            
            # Step 4: SIMPLE BUT EFFECTIVE USERNAME CHECKING
            self.send_log(chat_id, "👤 Entering username...")
            username_attempt = 1
            max_attempts = 8  # Increase attempts
            username = None

            while username_attempt <= max_attempts:
                username_field = self.find_element_safe(By.ID, "login")
                if not username_field:
                    self.send_log(chat_id, "❌ Username field not found")
                    return "error: Could not find username field"
                
                # Generate and try username
                current_username = self.generate_human_username()
                self.send_log(chat_id, f"🔄 Attempt {username_attempt}: Trying '{current_username}'")
                
                # Clear and type new username
                username_field.clear()
                time.sleep(0.5)
                
                if not self.human_type(username_field, current_username):
                    self.send_log(chat_id, "❌ Failed to type username")
                    return "error: Failed to type username"
                
                # Wait for validation (important!)
                time.sleep(3)
                
                # SIMPLE CHECK: Look for any "taken" or "not available" text
                page_text = self.driver.page_source.lower()
                
                if any(word in page_text for word in ["taken", "not available", "unavailable"]):
                    self.send_log(chat_id, f"❌ '{current_username}' not available")
                    username_attempt += 1
                    continue
                else:
                    # If no "taken" message, assume it's available
                    username = current_username
                    self.send_log(chat_id, f"✅ Username '{username}' is available!")
                    break

            if not username:
                self.send_log(chat_id, f"❌ Failed to find available username after {max_attempts} attempts")
                return "error: Could not find available username"
            
            # Step 5: Select country
            self.send_log(chat_id, "🌍 Selecting country...")
            country_dropdown = self.find_element_safe(By.ID, "country")
            if country_dropdown:
                from selenium.webdriver.support.ui import Select
                try:
                    select = Select(country_dropdown)
                    select.select_by_visible_text("India")
                    self.send_log(chat_id, "✅ Country selected: India")
                    time.sleep(1)
                except:
                    self.send_log(chat_id, "⚠️ Could not select country, continuing...")
            
            # Step 6: Find Create Account button - MULTIPLE SELECTORS
            self.send_log(chat_id, "🔍 Looking for Create Account button...")
            
            # Try multiple selectors for create account button
            create_btn = None
            button_selectors = [
                (By.XPATH, "//button[contains(text(), 'Create account')]"),
                (By.XPATH, "//button[contains(., 'Create account')]"),
                (By.CSS_SELECTOR, "button[type='submit']"),
                (By.CSS_SELECTOR, "button.btn-primary"),
                (By.CSS_SELECTOR, "button.signup-btn"),
                (By.XPATH, "//button[@data-signup-label='Create account']"),
                (By.XPATH, "//input[@type='submit']"),
                (By.XPATH, "//button[contains(@class, 'btn-primary')]"),
                (By.XPATH, "//button[contains(@class, 'btn-large')]")
            ]
            
            for by, selector in button_selectors:
                create_btn = self.find_clickable_safe(by, selector, timeout=10)
                if create_btn:
                    self.send_log(chat_id, f"✅ Create Account button found with: {by}")
                    break
            
            if not create_btn:
                # Last resort: Try to find any button and click it
                all_buttons = self.driver.find_elements(By.TAG_NAME, "button")
                self.send_log(chat_id, f"🔍 Found {len(all_buttons)} buttons on page")
                
                for i, button in enumerate(all_buttons):
                    button_text = button.text.strip()
                    if button_text and ("create" in button_text.lower() or "continue" in button_text.lower() or "next" in button_text.lower()):
                        create_btn = button
                        self.send_log(chat_id, f"✅ Found button with text: {button_text}")
                        break
                
                if not create_btn and len(all_buttons) > 0:
                    # Click the first button as last resort
                    create_btn = all_buttons[0]
                    self.send_log(chat_id, f"⚠️ Using first button as fallback: {create_btn.text}")
            
            if create_btn:
                # Scroll to button and click MULTIPLE TIMES
                self.driver.execute_script("arguments[0].scrollIntoView(true);", create_btn)
                time.sleep(1)
                
                # Multiple clicks (3 times) with 2 second delay
                self.send_log(chat_id, "🔄 Clicking button 2 times with 2 second delay...")
                for click_attempt in range(2):
                    try:
                        create_btn.click()
                        self.send_log(chat_id, f"✅ Click {click_attempt + 1} completed")
                        time.sleep(2)  # 2 second delay  clicks
                    except Exception as e:
                        self.send_log(chat_id, f"⚠️ Click {click_attempt + 1} failed: {e}")
                
                self.send_log(chat_id, "✅ All 2 clicks completed!")
                time.sleep(5)
            else:
                self.send_log(chat_id, "❌ No button found at all")
                return "error: Could not find any button to click"

            # Step 8: IMPROVED CAPTCHA DETECTION - Only after page fully loads
            current_url = self.driver.current_url
            page_source = self.driver.page_source.lower()

            self.send_log(chat_id, f"📄 Current URL: {current_url}")

            # Wait for page to fully load (important!)
            time.sleep(5)

            # IMPROVED CAPTCHA DETECTION - Multiple checks
            is_captcha = False
            captcha_indicators = [
                "please solve a puzzle",  # GitHub specific captcha text
                "solve a puzzle",         # Short version
                "recaptcha", 
                "challenge",
                "puzzle",
                "verify you are human"
            ]

            for indicator in captcha_indicators:
                if indicator in page_source:
                    is_captcha = True
                    self.send_log(chat_id, f"🔍 Captcha indicator found: '{indicator}'")
                    break

            # Check for REAL CAPTCHA
            if is_captcha:
                self.send_log(chat_id, "🛑 CAPTCHA detected! Need manual solving.")
                
                bot.send_message(chat_id, 
                    f"🔗 CAPTCHA Page Link:\n"
                    f"{current_url}\n\n"
                    f"👤 Current Details:\n"
                    f"Username: {username}\n"
                    f"Email: {email}\n"
                    f"Password: {password}\n\n"
                    f"🧩 Solve the puzzle manually and send: /continue"
                )
                
                user_sessions[chat_id] = {
                    'driver': self.driver,
                    'email': email,
                    'username': username,
                    'password': password,
                    'state': 'waiting_captcha',
                    'current_url': current_url
                }
                
                return "captcha_waiting"

            # Step 9: Check for OTP page (AFTER page loads properly)
            elif "sent a code" in page_source or "verify" in current_url or "otp" in current_url or "enter_otp" in current_url or "we've sent a verification code" in page_source:
                self.send_log(chat_id, "✅ Reached OTP page! Check email for verification code.")
                
                bot.send_message(chat_id,
                    f"📧 **OTP Verification Required**\n\n"
                    f"✅ Check your email: {email}\n"
                    f"🔢 Enter the 8-digit verification code:\n\n"
                    f"👤 Username: {username}\n"
                    f"🔑 Password: {password}\n\n"
                    f"📍 Just type the 8-digit code and send it here!"
                )
                
                user_sessions[chat_id] = {
                    'driver': self.driver,
                    'email': email,
                    'username': username,
                    'password': password,
                    'state': 'waiting_otp'
                }
                
                return "otp_waiting"

            # Step 10: Check if account created directly
            elif "github.com" in current_url and "signup" not in current_url and "join" not in current_url:
                self.send_log(chat_id, "🎉 Account created successfully without OTP/CAPTCHA!")
                
                # NOW AUTOMATICALLY LOGIN AND CREATE TOKEN
                self.send_log(chat_id, "🔄 Starting automatic login and token creation...")
                personal_token = self.auto_login_and_create_token(chat_id, username, password, email)
                
                success_msg = f"""
🎉 **GitHub Account Created Successfully!**

✅ **Direct Creation - No OTP/CAPTCHA Needed!**

👤 **Username:** `{username}`
📧 **Email:** `{email}`
🔑 **Password:** `{password}`

💻 **Login URL:** https://github.com/login
🔗 **Your Profile:** https://github.com/{username}
                """
                
                if personal_token:
                    success_msg += f"\n🔐 **Personal Access Token:** `{personal_token}`\n\n"
                    success_msg += "✅ **All scopes selected - Full permissions granted!**"
                else:
                    success_msg += f"\n❌ **Token creation failed, but account is created!**"
                
                bot.send_message(chat_id, success_msg)
                self.driver.quit()
                return "success"

            # Step 11: If still on some intermediate page, wait and check again
            else:
                self.send_log(chat_id, f"🔄 On intermediate page: {current_url}")
                self.send_log(chat_id, "⏳ Waiting 5 seconds for page transition...")
                time.sleep(5)
                
                # Check again after waiting
                current_url = self.driver.current_url
                page_source = self.driver.page_source.lower()
                
                # IMPROVED DETECTION - Check for specific texts
                if "sent a code" in page_source or "verify" in current_url or "otp" in current_url:
                    self.send_log(chat_id, "✅ Now reached OTP page! Check email.")
                    
                    bot.send_message(chat_id,
                        f"📧 **OTP Verification Required**\n\n"
                        f"✅ Check your email: {email}\n"
                        f"🔢 Enter the 8-digit verification code:\n\n"
                        f"👤 Username: {username}\n"
                        f"🔑 Password: {password}\n\n"
                        f"📍 Just type the 8-digit code and send it here!"
                    )
                    
                    user_sessions[chat_id] = {
                        'driver': self.driver,
                        'email': email,
                        'username': username,
                        'password': password,
                        'state': 'waiting_otp'
                    }
                    
                    return "otp_waiting"
                elif "solve a puzzle" in page_source or "please solve a puzzle" in page_source:
                    self.send_log(chat_id, "🛑 CAPTCHA detected on second check!")
                    
                    bot.send_message(chat_id, 
                        f"🔗 Solve CAPTCHA at: {current_url}\n\n"
                        f"👤 Username: {username}\n"
                        f"📧 Email: {email}\n"
                        f"🔑 Password: {password}\n\n"
                        f"✅ After solving, send: /continue"
                    )
                    
                    user_sessions[chat_id] = {
                        'driver': self.driver,
                        'email': email,
                        'username': username,
                        'password': password,
                        'state': 'waiting_captcha'
                    }
                    
                    return "captcha_waiting"
                elif "github.com" in current_url and "signup" not in current_url and "join" not in current_url:
                    self.send_log(chat_id, "🎉 Account created successfully after delay!")
                    
                    # NOW AUTOMATICALLY LOGIN AND CREATE TOKEN
                    self.send_log(chat_id, "🔄 Starting automatic login and token creation...")
                    personal_token = self.auto_login_and_create_token(chat_id, username, password, email)
                    
                    success_msg = f"""
🎉 **GitHub Account Created Successfully!**

✅ **Account Created After Page Transition**

👤 **Username:** `{username}`
📧 **Email:** `{email}`
🔑 **Password:** `{password}`

💻 **Login URL:** https://github.com/login
🔗 **Your Profile:** https://github.com/{username}
                    """
                    
                    if personal_token:
                        success_msg += f"\n🔐 **Personal Access Token:** `{personal_token}`\n\n"
                        success_msg += "✅ **All scopes selected - Full permissions granted!**"
                    else:
                        success_msg += f"\n❌ **Token creation failed, but account is created!**"
                    
                    bot.send_message(chat_id, success_msg)
                    self.driver.quit()
                    return "success"
                else:
                    self.send_log(chat_id, f"📧 If OTP received, send 8-digit code here. Current page: {current_url}")
                    
                    user_sessions[chat_id] = {
                        'driver': self.driver,
                        'email': email,
                        'username': username,
                        'password': password,
                        'state': 'waiting_otp'
                    }
                    
                    return "otp_waiting"
            
        except Exception as e:
            self.send_log(chat_id, f"❌ Creation error: {str(e)}")
            return f"error: {str(e)}"

    def continue_after_captcha(self, chat_id):
        """Continue after CAPTCHA is solved"""
        try:
            if chat_id not in user_sessions:
                return {'success': False, 'error': 'Session expired'}
            
            session = user_sessions[chat_id]
            self.send_log(chat_id, "🔄 Continuing after CAPTCHA...")
            
            # Check current page
            current_url = session['driver'].current_url
            self.send_log(chat_id, f"📄 Current page: {current_url}")
            
            # If we're on OTP page
            if "verify" in current_url or "otp" in current_url:
                self.send_log(chat_id, "✅ Reached OTP page! Check email for verification code.")
                session['state'] = 'waiting_otp'
                return {'success': True, 'state': 'otp_waiting'}
            
            # If account created directly
            elif "github.com" in current_url and "signup" not in current_url:
                self.send_log(chat_id, "🎉 Account created successfully!")
                
                # NOW AUTOMATICALLY LOGIN AND CREATE TOKEN
                self.send_log(chat_id, "🔄 Starting automatic login and token creation...")
                personal_token = self.auto_login_and_create_token(chat_id, session['username'], session['password'], session['email'])
                
                success_msg = f"""
🎉 GitHub Account Created Successfully!

👤 Username: {session['username']}
📧 Email: {session['email']}
🔑 Password: {session['password']}

💻 Login at: https://github.com/login
                """
                
                if personal_token:
                    success_msg += f"\n🔐 Personal Access Token: {personal_token}\n\n"
                    success_msg += "✅ All scopes selected - Full permissions granted!"
                else:
                    success_msg += f"\n❌ Token creation failed, but account is created!"
                
                bot.send_message(chat_id, success_msg)
                session['driver'].quit()
                del user_sessions[chat_id]
                return {'success': True, 'state': 'completed'}
            
            else:
                self.send_log(chat_id, f"🔄 Still on: {current_url}")
                return {'success': False, 'error': 'Still on CAPTCHA page or unknown page'}
                
        except Exception as e:
            self.send_log(chat_id, f"❌ Continue error: {str(e)}")
            return {'success': False, 'error': str(e)}

    def submit_otp(self, chat_id, otp_code):
        """Submit OTP code - FIXED for the actual GitHub OTP page"""
        try:
            if chat_id not in user_sessions:
                return {'success': False, 'error': 'Session expired'}
            
            session = user_sessions[chat_id]
            self.send_log(chat_id, f"🔢 Submitting OTP: {otp_code}")

            # SPECIFIC SELECTORS FOR GITHUB OTP PAGE
            self.send_log(chat_id, "🔍 Searching for all 8 OTP input fields...")
            
            # 1. Sabhi input fields ko dhoondhe (Find all 8 input boxes)
            all_otp_fields = session['driver'].find_elements(By.XPATH, "//input[@autocomplete='one-time-code']")
            
            if not all_otp_fields or len(all_otp_fields) < 8:
                # Fallback: Agar pehla selector kaam na kare, toh doosra try karein (maxlength='1' ke liye)
                all_otp_fields = session['driver'].find_elements(By.XPATH, "//input[@maxlength='1']")
            
            if not all_otp_fields or len(all_otp_fields) < 8:
                self.send_log(chat_id, "❌ Could not find the 8 individual OTP fields.")
                return {'success': False, 'error': 'OTP fields list not found (expected 8 inputs)'}

            self.send_log(chat_id, f"✅ Found {len(all_otp_fields)} individual OTP fields.")

            # 2. Digit-by-Digit Enter Karein (Enter digit by digit)
            self.send_log(chat_id, "⌨️ Entering OTP code digit-by-digit...")
            
            if len(all_otp_fields) >= len(otp_code):
                for i, digit in enumerate(otp_code):
                    # Har digit ko uske corresponding input box mein daalein
                    all_otp_fields[i].send_keys(digit)
                    # Human-like typing delay
                    time.sleep(random.uniform(0.05, 0.15)) 
                
                self.send_log(chat_id, "✅ OTP entered successfully.")
                
            else:
                self.send_log(chat_id, "❌ OTP fields count is less than code length.")
                return {'success': False, 'error': 'OTP fields count mismatch'}

            # FIND AND CLICK CONTINUE BUTTON
            self.send_log(chat_id, "🔍 Looking for Continue button...")
            
            continue_btn = None
            button_selectors = [
                (By.XPATH, "//button[contains(text(), 'Continue')]"),
                (By.XPATH, "//button[contains(text(), 'Verify')]"),
                (By.XPATH, "//button[@type='submit']"),
                (By.XPATH, "//input[@type='submit']"),
                (By.XPATH, "//button[contains(@class, 'btn-primary')]"),
                (By.XPATH, "//button[contains(@class, 'js-octocaptcha-submit')]"),
                (By.XPATH, "//button[contains(@data-optimizely-event, 'submit')]"),
                # GitHub specific
                (By.XPATH, "//button[contains(@data-js-form-submit, 'true')]"),
                (By.XPATH, "//button[contains(@data-disable-invalid, 'true')]")
            ]
            
            for by, selector in button_selectors:
                continue_btn = self.find_clickable_safe(by, selector, timeout=10)
                if continue_btn:
                    self.send_log(chat_id, f"✅ Continue button found with: {by}")
                    break

            # If button not found, try to find by text content
            if not continue_btn:
                all_buttons = session['driver'].find_elements(By.TAG_NAME, "button")
                self.send_log(chat_id, f"🔍 Found {len(all_buttons)} buttons on page")
                
                for i, btn in enumerate(all_buttons):
                    btn_text = btn.text.strip()
                    if btn_text and any(word in btn_text.lower() for word in ["continue", "verify", "submit"]):
                        continue_btn = btn
                        self.send_log(chat_id, f"✅ Found button with text: '{btn_text}'")
                        break

            if continue_btn:
                # Scroll to button
                session['driver'].execute_script("arguments[0].scrollIntoView(true);", continue_btn)
                time.sleep(1)
                
                # Click button
                continue_btn.click()
                self.send_log(chat_id, "✅ Continue button clicked!")
                time.sleep(5)  # Wait for page transition
            else:
                self.send_log(chat_id, "❌ Continue button not found, trying Enter key...")
                # Try pressing Enter
                all_otp_fields[0].send_keys(Keys.RETURN)
                time.sleep(5)

            # CHECK RESULT
            current_url = session['driver'].current_url
            page_source = session['driver'].page_source.lower()
            
            self.send_log(chat_id, f"📄 Current URL after OTP: {current_url}")

            # Check if account creation was successful
            if "github.com" in current_url and "signup" not in current_url and "join" not in current_url:
                self.send_log(chat_id, "🎉 Account created successfully!")
                
                # NOW AUTOMATICALLY LOGIN AND CREATE TOKEN
                self.send_log(chat_id, "🔄 Starting automatic login and token creation...")
                personal_token = self.auto_login_and_create_token(chat_id, session['username'], session['password'], session['email'])
                
                # Clean up
                session['driver'].quit()
                del user_sessions[chat_id]
                
                result_data = {
                    'success': True,
                    'username': session['username'],
                    'email': session['email'],
                    'password': session['password']
                }
                
                if personal_token:
                    result_data['personal_token'] = personal_token
                
                return result_data
            else:
                self.send_log(chat_id, "🔄 Still on OTP page or intermediate page")
                return {'success': False, 'error': 'Still on OTP page - verification may have failed'}
                
        except Exception as e:
            self.send_log(chat_id, f"❌ OTP submission error: {str(e)}")
            return {'success': False, 'error': str(e)}

# Bot instance
creator = GitHubStealthCreator()

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = """
🚀 GitHub Auto Creator - ADVANCED STEALTH MODE

✅ Human-like Usernames
✅ Random User Agents
✅ CAPTCHA Detection & Support 
✅ Fixed Password: Trending_4792
✅ Multiple Button Selectors
✅ Live Step-by-Step Logs
✅ AUTO LOGIN & PERSONAL ACCESS TOKEN CREATION
✅ ALL SCOPES SELECTED - FULL PERMISSIONS
✅ INCOGNITO MODE - No tracking

Commands:
/create email@gmail.com
/debug
/status
    """
    bot.reply_to(message, welcome_text)

@bot.message_handler(commands=['create'])
def start_creation(message):
    """Create account without proxy"""
    try:
        chat_id = message.chat.id
        email = message.text.split()[1]
        
        if "@" not in email or "." not in email:
            bot.reply_to(message, "❌ Please enter a valid email address!")
            return
        
        bot.reply_to(message, f"🔄 Creating GitHub account for: {email}\n\nYou'll get live updates...")
        
        result = creator.start_creation(email, chat_id)
        
        if result != "otp_waiting" and result != "captcha_waiting" and "error" in result:
            bot.send_message(chat_id, f"❌ Final Error: {result}")
            
    except IndexError:
        bot.reply_to(message, "❌ Usage: /create email@gmail.com")
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Error: {str(e)}")

@bot.message_handler(commands=['debug'])
def debug_bot(message):
    """Debug bot functionality"""
    chat_id = message.chat.id
    bot.send_message(chat_id, "🔧 Debugging bot...")
    
    try:
        test_driver = GitHubStealthCreator()
        if test_driver.setup_driver(chat_id=chat_id):
            bot.send_message(chat_id, "✅ Driver: WORKING")
            
            # Test user agent
            user_agent = test_driver.driver.execute_script("return navigator.userAgent;")
            bot.send_message(chat_id, f"🔍 User Agent: {user_agent}")
            
            test_driver.driver.get("https://github.com/signup")
            time.sleep(2)
            
            email_field = test_driver.find_element_safe(By.ID, "email")
            if email_field:
                bot.send_message(chat_id, "✅ Email Field: FOUND")
            else:
                bot.send_message(chat_id, "❌ Email Field: NOT FOUND")
            
            test_driver.driver.quit()
            bot.send_message(chat_id, "🔧 Debug completed!")
        else:
            bot.send_message(chat_id, "❌ Driver: FAILED")
    except Exception as e:
        bot.send_message(chat_id, f"❌ Debug error: {e}")

@bot.message_handler(commands=['status'])
def status_check(message):
    """Check bot status"""
    chat_id = message.chat.id
    status_msg = "✅ Bot is alive with advanced stealth features!\n\n"
    
    status_msg += f"👥 Total active sessions: {len(user_sessions)}"
    bot.reply_to(message, status_msg)

@bot.message_handler(func=lambda message: True)
def handle_otp(message):
    chat_id = message.chat.id
    text = message.text.strip()
    
    if chat_id in user_sessions and user_sessions[chat_id]['state'] == 'waiting_otp':
        if text.isdigit() and (len(text) == 6 or len(text) == 8):  # Accept both 6 and 8 digit codes
            bot.send_message(chat_id, f"🔄 Verifying OTP code: {text}")
            
            result = creator.submit_otp(chat_id, text)
            
            if result['success']:
                success_msg = f"""
🎉 GitHub Account Created Successfully!

👤 Username: {result['username']}
📧 Email: {result['email']}
🔑 Password: {result['password']}

💻 Login at: https://github.com/login
🔗 Profile: https://github.com/{result['username']}
                """
                
                if 'personal_token' in result:
                    success_msg += f"\n🔐 Personal Access Token: {result['personal_token']}\n\n"
                    success_msg += "✅ All scopes selected - Full permissions granted!"
                
                bot.send_message(chat_id, success_msg)
            else:
                bot.send_message(chat_id, f"❌ OTP verification failed: {result['error']}")
        else:
            bot.send_message(chat_id, "❌ Please send a valid 6 or 8-digit OTP code")

if __name__ == "__main__":
    print("🤖 GitHub Auto Creator Started...")
    print("🔧 Advanced Stealth Mode with User Agents")
    print("🔐 Auto Login & Token Creation Enabled")
    print("🕵️ Incognito Mode Activated")
    bot.polling()
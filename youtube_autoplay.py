"""
YouTube Subscription Autoplay Module

Opens Chrome, navigates to YouTube subscriptions, and autoplays the first video.
"""

import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager


class YouTubeAutoplay:
    """Handles YouTube subscription autoplay functionality."""

    SUBSCRIPTIONS_URL = "https://www.youtube.com/feed/subscriptions"

    def __init__(self, use_profile=True, profile_path=None):
        """
        Initialize the YouTube autoplay handler.

        Args:
            use_profile: If True, uses existing Chrome profile to maintain login
            profile_path: Custom Chrome profile path (optional)
        """
        self.use_profile = use_profile
        self.profile_path = profile_path or self._get_default_profile_path()
        self.driver = None

    def _get_default_profile_path(self):
        """Get the default Chrome profile path based on OS."""
        home = os.path.expanduser("~")

        if os.name == 'nt':  # Windows
            return os.path.join(home, "AppData", "Local", "Google", "Chrome", "User Data")
        elif os.name == 'posix':
            if 'darwin' in os.uname().sysname.lower():  # macOS
                return os.path.join(home, "Library", "Application Support", "Google", "Chrome")
            else:  # Linux
                return os.path.join(home, ".config", "google-chrome")
        return None

    def _setup_driver(self):
        """Configure and create the Chrome WebDriver."""
        options = Options()

        # Use existing Chrome profile to maintain YouTube login
        if self.use_profile and self.profile_path and os.path.exists(self.profile_path):
            options.add_argument(f"--user-data-dir={self.profile_path}")
            options.add_argument("--profile-directory=Default")

        # Standard options for better performance
        options.add_argument("--start-maximized")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)

        # Autoplay settings
        options.add_argument("--autoplay-policy=no-user-gesture-required")

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)

        # Remove webdriver flag to appear more like regular browser
        self.driver.execute_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )

    def play_subscription_video(self):
        """
        Open YouTube subscriptions and play the first video.

        Returns:
            bool: True if video started successfully, False otherwise
        """
        try:
            self._setup_driver()

            # Navigate to subscriptions page
            print("Opening YouTube subscriptions...")
            self.driver.get(self.SUBSCRIPTIONS_URL)

            # Wait for page to load
            wait = WebDriverWait(self.driver, 15)

            # Check if logged in by looking for subscription content
            try:
                # Wait for video thumbnails to appear
                video_selector = "ytd-rich-item-renderer a#thumbnail"
                wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, video_selector)))

                # Find and click the first video
                print("Finding first subscription video...")
                first_video = self.driver.find_element(By.CSS_SELECTOR, video_selector)

                # Scroll to make sure it's visible
                self.driver.execute_script("arguments[0].scrollIntoView(true);", first_video)
                time.sleep(0.5)

                # Click to play
                print("Starting video playback...")
                first_video.click()

                # Wait for video player to load
                wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "video")))
                print("Video is now playing!")

                return True

            except TimeoutException:
                print("Could not find subscription videos. Please make sure you're logged into YouTube.")
                print("The browser will stay open so you can log in manually.")
                return False

        except Exception as e:
            print(f"Error: {e}")
            return False

    def keep_open(self):
        """Keep the browser open until user closes it."""
        if self.driver:
            print("\nBrowser will stay open. Close it manually when done.")
            try:
                while True:
                    # Check if browser is still open
                    _ = self.driver.current_url
                    time.sleep(1)
            except:
                pass

    def close(self):
        """Close the browser."""
        if self.driver:
            self.driver.quit()
            self.driver = None


def play_youtube_subscription():
    """Convenience function to play a YouTube subscription video."""
    player = YouTubeAutoplay()
    success = player.play_subscription_video()

    if success:
        player.keep_open()
    else:
        # Keep open for manual login if needed
        player.keep_open()

    return success


if __name__ == "__main__":
    play_youtube_subscription()

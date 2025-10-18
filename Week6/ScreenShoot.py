import pyautogui
from datetime import datetime

def take_screenshot():
    # Get the current timestamp for unique filename
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"screenshot_{timestamp}.png"

    # Take the screenshot
    screenshot = pyautogui.screenshot()

    # Save the screenshot
    screenshot.save(filename)
    print(f"Screenshot saved as {filename}")

if __name__ == "__main__":
    print("Taking a screenshot...")
    take_screenshot()

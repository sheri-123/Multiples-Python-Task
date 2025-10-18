import time
from win10toast import ToastNotifier
import pyautogui
from datetime import datetime
import cv2
from pynput import keyboard

# Global flag to indicate if a key was pressed
key_pressed = False

# Function to handle key presses
def on_press(key):
    global key_pressed
    key_pressed = True  # Set the flag to True when a key is pressed
    try:
        print(f"Key pressed: {key.char}")
    except AttributeError:
        print(f"Special key pressed: {key}")

# Function to show a toast notification
def show_notification():
    toaster = ToastNotifier()
    toaster.show_toast(
        "Shaheryar Ali",
        "We are tracking you. Please focus on your work carefully!",
        duration=10
    )

# Function to capture and save an image using the webcam
def capture_and_save_image():
    camera = cv2.VideoCapture(0)   
    if not camera.isOpened():
        print("Error: Could not access the webcam.")
        return

    ret, frame = camera.read()

    if ret:
        filename = 'captured_image.jpg'
        cv2.imwrite(filename, frame)
        print(f"Image saved as {filename}")
    else:
        print("Error: Could not capture an image.")

    camera.release()
    cv2.destroyAllWindows()

# Function to capture a screenshot
def capture_screenshot():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"screenshot_{timestamp}.png"
    screenshot = pyautogui.screenshot()
    screenshot.save(filename)
    print(f"Screenshot saved as {filename}")

# Main loop
def main():
    global key_pressed

    # Start a keyboard listener in a separate thread
    with keyboard.Listener(on_press=on_press) as listener:
        while True:
            key_pressed = False  # Reset the key press flag at the start of the countdown

            # Countdown timer
            for i in range(10, 0, -1):
                print(i)
                time.sleep(1)  # Wait for 1 second
                if key_pressed:  # If a key is pressed, reset the countdown
                    print("Key press detected! Resetting countdown.")
                    break

            # If the countdown completed without interruption, proceed with actions
            if not key_pressed:
                # Show notification
                show_notification()

                # Capture and save an image
                capture_and_save_image()

                # Capture a screenshot
                capture_screenshot()

        listener.join()  # Keep the listener running

if __name__ == "__main__":
    main()

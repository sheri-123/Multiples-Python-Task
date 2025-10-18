import keyboard

def keypress_detector():
    print("Keypress Detector Started. Press 'ESC' to exit.")

    # Callback function for keypress
    def on_key_event(event):
        print(f"Key '{event.name}' pressed at {event.time}")

    # Start listening for key events
    keyboard.hook(on_key_event)

    # Keep the program running until 'ESC' is pressed
    keyboard.wait('esc')
    print("Keypress Detector Stopped.")

if __name__ == "__main__":
    keypress_detector()

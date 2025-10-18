import cv2

def capture_and_save_image():
    # Open the default webcam (camera index 0)
    camera = cv2.VideoCapture(0)
    
    if not camera.isOpened():
        print("Error: Could not access the camera.")
        return
    
    print("Press 's' to save the picture or 'q' to quit without saving.")
    
    while True:
        # Capture a frame from the webcam
        ret, frame = camera.read()
        if not ret:
            print("Error: Failed to capture image.")
            break
        
        # Display the frame in a window
        cv2.imshow("Capture Image", frame)
        
        # Wait for key press
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):  # Save the picture if 's' is pressed
            file_name = "captured_image.jpg"
            cv2.imwrite(file_name, frame)
            print(f"Image saved as {file_name}")
            break
        elif key == ord('q'):  # Quit without saving if 'q' is pressed
            print("Exiting without saving.")
            break
    
    # Release the camera and close the window
    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    capture_and_save_image()

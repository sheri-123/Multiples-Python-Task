from win10toast import ToastNotifier

# Create an instance of ToastNotifier
toaster = ToastNotifier()

# Show a toast notification
toaster.show_toast("Shaheryar Ali", 
                   "This is the message of the notification.", 
                   duration=10)  # Duration in seconds

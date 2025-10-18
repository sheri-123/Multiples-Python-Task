# Import the 'datetime' module to work with date and time
import datetime

from datetime import datetime
currentDateAndTime = datetime.now()

print("The current date and time is", currentDateAndTime)
# Output: The current date and time is 2022-03-19 10:05:39.482383

currentTime = currentDateAndTime.strftime("%I:%M:%S")
print("The current time is", currentTime)
# The current time is 10:06:55

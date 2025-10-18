from datetime import datetime
import pytz

# Get the time zone for the UK
uk_tz = pytz.timezone('Europe/London')

# Get the current time in UTC
utc_time = datetime.now(pytz.utc)

# Convert the UTC time to UK time
uk_time = utc_time.astimezone(uk_tz)

# Print the UK time
print("Current UK Time:", uk_time.strftime('%Y-%m-%d %H:%M:%S'))

import requests
from datetime import datetime
import smtplib

# # data from the json will be returned as a string, you need to convert to a int(or float)

MY_LAT = -19.093 # test latitude
MY_LONG = -180.19527 # test longitude

response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()
data = response.json()

iss_latitude = float(data["iss_position"]["latitude"])
iss_longitude = float(data["iss_position"]["longitude"])

parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

time_now = datetime.now().hour


#If the ISS is close to my current position(Your position is within +5 or -5 degrees of the ISS position.)
# and it is currently dark
# Then send me an email to tell me to look up.
# BONUS: run the code every 60 seconds.

my_email = "programtesting67@gmail.com"
password = "rpyf oyaf vuuy atmv"


# Check if you are close to ISS
difference_lat = MY_LAT - iss_latitude
difference_lng = MY_LONG - iss_longitude

print(difference_lat)
print(difference_lng)

is_close = False
if abs(difference_lng) <= 5 and abs(difference_lat) <= 5:
    is_close = True

# Check if it is currently dark
is_dark = False
if time_now >= sunset:
    is_dark = True

print(f"isclose:{is_close}")
print(f"isdark{is_dark}")

if is_close and is_dark:
    with smtplib.SMTP("smtp.gmail.com", port=587) as s:
        s.starttls()
        s.login(user=my_email,password= password)
        s.sendmail(from_addr=my_email,
                   to_addrs="programtesting67@gmail.com",
                   msg=f"Subject: Its Here\n\n Look Up")
else:
    print("Is not close or dark?")



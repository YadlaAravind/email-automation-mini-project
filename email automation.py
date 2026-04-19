#Email Automation
'''gjyj flnt zoze xsxo'''
import random
import math
import smtplib#simple mail transfer protocol library

digits="0123456789"
OTP=""

for i in range(6):
    OTP+=digits[math.floor(random.random()*10)]
otp=OTP+"is your otp"
msg=otp

s=smtplib.SMTP("smtp.gmail.com",587)
s.starttls()
s.login("aravindyadla6@gmail.com","gjyj flnt zoze xsxo")
user="aravindyadla6@gmail.com"
email=input("enter the mail which you want to send Otp")
s.sendmail(user,email,msg)

while True:
    a=input("enter the otp")
    if a==OTP:
        print("correct otp")
    else:
        print("wrong otp")
        break

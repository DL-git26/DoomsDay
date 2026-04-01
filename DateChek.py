date = input ("Enter a date in the format of yyyy/mm/dd: ")
date_as_list = date.split("/")
try:
    dd=int(date_as_list[2])
except:
    date = input ("Invalid date format. Please enter the date in the format of yyyy/mm/dd: ")
try:
    mm=int(date_as_list[1])
except:
    date = input ("Invalid date format. Please enter the date in the format of yyyy/mm/dd: ")
try:
    yyyy=int(date_as_list[0])
except:
    date = input ("Invalid date format. Please enter the date in the format of yyyy/mm/dd: ")

print (date_as_list)
print (dd)
print (mm)
print (yyyy)


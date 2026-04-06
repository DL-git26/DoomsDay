while True:
    try:
        date_as_list = input("Enter a date in the format of yyyy/mm/dd: ").split("/")
        dd=int(date_as_list[2])
        mm=int(date_as_list[1])
        yyyy=int(date_as_list[0])

        if yyyy % 4 == 0 and (yyyy % 100 != 0 or yyyy % 400 == 0): is_leap_year = True
        else: is_leap_year = False

        if mm > 12 or mm < 1:             raise ValueError
        if mm == 1 or mm == 3 or mm == 5 or mm == 7 or mm == 8 or mm == 10 or mm == 12:
            if dd > 31 or dd < 1:         raise ValueError
        elif mm == 4 or mm == 6 or mm == 9 or mm == 11:
            if dd > 30 or dd < 1:         raise ValueError
        elif mm == 2:
            if is_leap_year:
                if dd > 29 or dd < 1:     raise ValueError
            else:
                if dd > 28 or dd < 1:     raise ValueError
        break
    except:
        date_as_list = input ("You entered it incorrectly. Enter a date in the format of yyyy/mm/dd: ")


year_rounded_down = (yyyy // 100)

if year_rounded_down % 4 == 1:
    doomsday_of_century = 5
elif year_rounded_down % 4 == 2:
    doomsday_of_century = 0
elif year_rounded_down % 4 == 3:
    doomsday_of_century = 3
else: doomsday_of_century = 2

doomsday_of_year = ((yyyy % 100) + ((yyyy % 100) // 4) + doomsday_of_century) % 7

def calculate_doomsday_of_month(mm, is_leap_year):
    if mm == 1:
        if is_leap_year:
            return 4
        else: return 3
    elif mm == 2:
        if is_leap_year:
            return 29
        else: return 28
    elif mm == 3:
        return 14
    elif mm == 4:
        return 4
    elif mm == 5:
        return 9
    elif mm == 6:
        return 6
    elif mm == 7:
        return 11
    elif mm == 8:
        return 8
    elif mm == 9:
        return 5
    elif mm == 10:
        return 10
    elif mm == 11:
        return 7
    else: return 12

day_as_digit = ((dd - calculate_doomsday_of_month(mm, is_leap_year)) + doomsday_of_year) % 7
days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
day = days[day_as_digit]

months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
date = f"{str(dd) + ('th' if 10 <= dd % 100 <= 13 else 'st' if dd % 10 == 1 else 'nd' if dd % 10 == 2 else 'rd' if dd % 10 == 3 else 'th')} of {months[mm-1]} {yyyy}"

print (f"The day of the week for the {date} is {day}.")
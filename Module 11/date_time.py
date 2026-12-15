import datetime

current_datetime=datetime.datetime.now()

def print_details():
    print('Year: ',current_datetime.year)
    print("Month: ",current_datetime.month)
    print("Day: ",current_datetime.day)
    print("-------"*3)
    print("Hour: ",current_datetime.hour)
    print("Minutes: ",current_datetime.minute)
    print("Timezone: ",current_datetime.tzinfo)

def specific_date(year:int,month:int,day:int)->datetime.date:
    return datetime.date(year,month,day)


def main():
    print_details()
    print(current_datetime)
    print(current_datetime.date())
    print(current_datetime.time())
    print(specific_date(2008,11,23))

if __name__=="__main__":
    main()
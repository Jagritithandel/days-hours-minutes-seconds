seconds=int(input("enter the no. of seconds : "))
days=seconds//(24*60*60)
seconds=seconds%(24*60*60)
hours=seconds//(60*60)
seconds=seconds%(60*60)
minutes=seconds//60
seconds=seconds%60
print("days :",days)
print("hours :",hours)
print("mintues :",minutes)
print("seconds :",seconds)

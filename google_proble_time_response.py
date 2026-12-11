# WAP to chek google search time response :>>>>
response_time = [120, 480, 180]
t = response_time[1]
print(t)
if(t >= 500):
    print(" critical alert : sarver slow")
elif(t >= 200 and t > 500):
    print("worning : slitght delay")
else:
    print("Normale server")




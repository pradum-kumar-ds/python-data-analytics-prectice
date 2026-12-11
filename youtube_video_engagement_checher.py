# WAP to chek youtube video engegement 
views = [1200, 1500, 900, 5000]
total_views = sum(views)
total_day = len(views)
avg_views = total_views / total_day
print(avg_views)
if(avg_views > 2000 ):
    print("Trending Video")
elif(avg_views >=1000 and avg_views <= 2000 ):
    print("Good Growth")
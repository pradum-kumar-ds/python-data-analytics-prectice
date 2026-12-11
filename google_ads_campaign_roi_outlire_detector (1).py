#WAP to check google ads campaign roi outlier detector 
daily_clicks = [320, 410, 150, 890, 380]
min_clicks = min(daily_clicks)
max_clicks = max(daily_clicks)
clicks_range = max_clicks - min_clicks
total_clicks = sum(daily_clicks)
total_day = len(daily_clicks)
total_clicks_avg = total_clicks / total_day
print("The clicks range is:", clicks_range)
print("The average clicks is:", total_clicks_avg)
if(clicks_range > 500 and  total_clicks_avg <= 400):
    print("unstable traffic(check outlier)")
else:
    print("steady campaign")

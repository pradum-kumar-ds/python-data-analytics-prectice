#WAP to chek google ads campaing roi outlier detector 
daily_clicks = [320, 410, 150, 890, 380]
min_clicks = min(daily_clicks)
max_clicks = max(daily_clicks)
click_range = max_clicks - min_clicks
total_clicks = sum(daily_clicks)
total_day = len(daily_clicks)
total_clicks_avg = total_clicks / total_day
print(click_range)
print(total_clicks_avg)
if(click_range > 500 and  total_clicks_avg <= 400):
    print("unstable traffic(chek outlier)")
else:
    print("steady compaign")

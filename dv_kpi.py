#!/usr/bin/env python
# coding: utf-8

# # Data from firebase @udaipurvibes
# using firebase module 

# In[1]:


from firebase import firebase # firebase module
firebase = firebase.FirebaseApplication(
    'https://udaipur-vibes-230910.firebaseio.com/',None)

whole_data = firebase.get('/shop',None) # for geting the shop node, this is our whole data


# ## Printing & checking it's type our whole data

# In[2]:


print(whole_data) 
'''
this is a dictonary type data (json). We need to convert this data into pandas dataframe
'''


# ## Converting dictonary (json format) data into pandas data frame

# In[ ]:


import pandas as pd
whole_data_frame = pd.DataFrame.from_dict(whole_data) # dict to pd data frame


# In[ ]:


whole_data_frame # data comes in traits * shops, we need shops * traits
# We will transpose our data


# In[ ]:


whole_data_frame = whole_data_frame.T # Transpose


# In[ ]:


whole_data_frame # It is well formed whole data


# # We will filter data for particular shop
# shop = shop_name

# In[ ]:


shop_name = 'Patanjali Shop, Udaipur' # This is a shop name which wil be displayed on the screen in string format


# In[ ]:


shop_data_frame = whole_data_frame[whole_data_frame['shop_name'] == shop_name] # filtering data based on the shop_name


# In[ ]:


shop_data_frame


# # Operations on data frame for DVs

# ### Value Coloumn

# In[ ]:


shop_data_frame['quantity'] = shop_data_frame['quantity'].astype('int64')

shop_data_frame['sold_price'] = shop_data_frame['sold_price'].astype('int64')

''' 
converted dataframe objects to int type
'''


# In[ ]:


shop_data_frame['product_total'] = shop_data_frame['quantity'] * shop_data_frame['sold_price']


# In[ ]:


shop_data_frame


# In[ ]:


shop_data_frame.sort_values(by='date', inplace=True, ascending=False) #sorted in order of newest first


# In[ ]:


shop_data_frame


#  ### Date Time for the week bar graph 

# In[ ]:


from datetime import datetime # python package is used ot calculate the current date/time

shop_data_frame['date'] = pd.to_datetime(shop_data_frame['date']) # converted into datetime type
shop_data_frame['day'] = shop_data_frame['date'].dt.day_name() #new coloumn for days


# In[ ]:


shop_data_frame


# In[ ]:


'''
we need the current time using which we can calculate the most recent data
'''
now = datetime.now()


# In[ ]:


now


# In[ ]:


'''
For particular day, we need to calculate total earning of day
'''
shop_data_frame['day_total'] = shop_data_frame.groupby(['day','date'])['product_total'].transform('sum')


# In[ ]:


shop_data_frame['date'][0]


# # KPIs (Key Performance Indicators)
#     1. Sales Graph:
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     2. Gender Bar:
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     3. Pie Chart
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     4. Heat Map
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     5. Gauge Meter
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report
#     6. Real-Time Tracker
#         a. Daily Report
#         b. Weekly Report
#         c. Monthly Report
#         d. Yearly Report

# # 1. Sales Graph
#     1. Daily Report
#     2. Weekly Report
#     3. Monthly Report
#     4. Yearly Report

# In[ ]:


'''
here, week days is on x-axis
and week_price is on y-axix'''

# modules for ploting

import numpy as np
import matplotlib.pyplot as plt


# ## 1. Daily Report (Sales Graph)
#     Inputs: Last One Day of data_frame & their total Sales of that day, 
#     Outputs: Bar Chart (Day v/s Day's Sales)

# In[ ]:


start_date = shop_data_frame['date'][0]
particular_date = start_date  # the particular date on which you want to see that how much we earned 
particular_day= shop_data_frame['day'][0]
day_list = ['Monday', 'Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']


# In[ ]:


particular_total_sailings = shop_data_frame['day_total'][0]
for i in range(0,5):
    particular_total_sailings = np.append(particular_total_sailings,0)
    particular_day = np. append(particular_day,"")
    particular_date = np.append(particular_date,"")


# In[ ]:


daily_sailings_report = plt.bar(particular_day, particular_total_sailings, align='center', edgecolor='bk',color='b',width = 0.1)
plt.xlabel("Day" + ": "+str(start_date.day) + "-" + str(start_date.month)+"-" + str(start_date.year))
plt.ylabel('Sales in Rupee')
title = 'Sales Report ' + "(" + str(start_date.day) + "-" + str(start_date.month)+"-" + str(start_date.year) + ")"
plt.title(title)
plt.legend("₹")

plt.ylim(0,max(particular_total_sailings) + 100)
plt.figure(figsize=(4,2)) #for changing figure size
plt.show()
#Perfect Weekly Report
# For Bugs Quiry: You are welcomed.


# In[ ]:





# ## 2. Weekly Report (Sales Graph)
#     Input: Last seven days of data_frame & their total sellings of each day,
#     Output: Bar chart (Week Days v/s Total Product Selling)

# In[ ]:


'''
we will use now as our current date and time
'''
start_date = shop_data_frame['date'][0]
last_date = shop_data_frame['date'][0] - pd.DateOffset(weeks=1)
week_days = shop_data_frame['day'][0]

week_list = ['Monday', 'Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
week_day_index = week_list.index(week_days)
week_days_list=[]
for i in range(week_day_index, -1,-1):
    week_days_list.append(week_list[i])
for i in range(6, week_day_index,-1):
    week_days_list.append(week_list[i])


# In[ ]:


week_days_list


# In[ ]:


shop_data_frame['week_no'] = shop_data_frame['date'].dt.week


# In[ ]:


shop_data_frame


# In[ ]:


'''We will calculate week earning using the date values because,
there could be multiple dates on which days are similar'''
def find_index(date):
    for i in range(0,shop_data_frame['date'].count()):
        if(date == shop_data_frame['date'][i]):
            return i
    return 0

week_earnings = []
date = shop_data_frame['date'][0]
week_earnings.append(shop_data_frame['day_total'][0])
for i in range(1,7,1):
    date -=pd.DateOffset(days=1)
    index = find_index(date)
    if(index==0):
        week_earnings.append(0)
    else:
        value = shop_data_frame['day_total'][index]
        week_earnings.append(value)


# In[ ]:


date


# In[ ]:


week_earnings


# In[ ]:


week_days_list


# In[ ]:


for i in range(0,7):
    week_days_list[i] = week_days_list[i][0:3]


# In[ ]:


week_days_list


# In[ ]:


weekly_sailing_report = plt.bar(week_days_list, week_earnings, align='center', edgecolor='bk',color='b',width = 0.7)
plt.xlabel('Week Days')
plt.ylabel('Sales in Rupee')
title = "Sales" + " (" + str(start_date.day)+"-"+str(start_date.month)+"-"+str(start_date.year)+" to "+str(last_date.day)+"-"+str(last_date.month)+"-"+str(last_date.year)+ ")"
plt.title(title)
plt.legend("₹")
plt.ylim(0,max(week_earnings) + 100)
plt.figure(figsize=(400,20)) #for changing figure size
plt.show()
#Perfect Weekly Report
# For Bugs Quiry: You are welcomed.


# ## 3. Monthly Report (Sales Graph)
#     Input: Sailing data of one month
#     Output: Days v/s Sailings Bar Graph

# In[ ]:


'''
We will use last value as our current date & time
'''
current_date = shop_data_frame['date'][0]
current_month = current_date.month
last_date =current_date - pd.DateOffset(days=current_date.day) + pd.DateOffset(months=1)
start_date = current_date - pd.DateOffset(days=current_date.day)
total_days = (last_date-start_date).days
month_days_list =[[1,7],[8,14],[15,21],[22,28]]
monthly_sailings_new=["1-7","8-14","15-21","21-28"]
if total_days==29:
    month_days_list.append([29])
    monthly_sailings_new("29")
elif total_days==30:
    month_days_list.append([29,30])
    month_sailings_new.append("29-30")
elif total_days==31:
    month_days_list.append([29,31])
    monthly_sailings_new.append("29-31")


# In[ ]:


month_days_list


# In[ ]:


monthly_sailings=[]
def total_sailings(fs, range_date):
    start = fs[0]
    sd = range_date+pd.DateOffset(days=start)
    end = fs[1]
    ed = range_date+pd.DateOffset(days=end)
    temp_data_frame = (shop_data_frame['date'] >= sd )& (shop_data_frame['date']<=ed)
    new_df = shop_data_frame.loc[temp_data_frame]
    total_sum = new_df['product_total'].sum()
    return total_sum


# In[ ]:


ler = len(month_days_list)
for i in range(0,ler,1):
    calculated_total_sailing = total_sailings(month_days_list[i],start_date)
    monthly_sailings.append(calculated_total_sailing)


# In[ ]:


monthly_sailings


# In[ ]:


monthly_sailing_report = plt.bar(monthly_sailings_new, monthly_sailings, align='center', edgecolor='bk',color='b',width = 0.7)
plt.xlabel('Days')
plt.ylabel('Sales in Rupee')
month_list = ["January","February","March","April","May","June","July", "August", "September", "October", "November", "December"]
title = 'Sales Report' + " (" + str(month_list[start_date.month - 1])+ ")";
plt.title( title)
plt.legend("₹")
plt.ylim(0,max(monthly_sailings) + 100)
plt.figure(figsize=(400,20)) #for changing figure size
plt.show()
#Perfect Weekly Report
# For Bugs Quiry: You are welcomed.


# In[ ]:





# ## 4. Yearly Report (Sales Graph)
# Input: Last one year data_frame & their total Sales of each day 
# 
# Output: Bar chart (Months v/s Total Product Sales)

# In[ ]:



shop_data_frame['month'] = shop_data_frame['date'].dt.month_name() #new coloumn for days
shop_data_frame['year'] = shop_data_frame['date'].dt.year
'''
we will use now as our current date and time
'''
start_date = shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(years=1)
year_month= shop_data_frame['month'][0]
month_list = ["January","February","March","April","May","June","July", "August", "September", "October", "November", "December"]

year_month_index = month_list.index(year_month)
year_month_list=[]
for i in range(year_month_index, -1,-1):
    year_month_list.append(month_list[i])
for i in range(11,year_month_index, -1):
    year_month_list.append(month_list[i])


# In[ ]:


year_month_list


# In[ ]:


'''We will calculate month earning using the date values because,
there could be multiple dates on which months are similar'''
shop_data_frame['month_total']= shop_data_frame.groupby(['month','year'])['product_total'].transform('sum')
shop_data_frame


# In[ ]:


month_earnings = []
month_current = shop_data_frame['date'][0].month
year_current = shop_data_frame['date'][0].year

def find_month_total(m,y):
    for i in range(0, shop_data_frame['date'].count()):
        if shop_data_frame['date'][i].month ==m:
            if shop_data_frame['date'][i].year ==y:
                return shop_data_frame['month_total'][i]
    return 0;

for i in range(month_current, 0, -1):
    value=0
    value = find_month_total(i,year_current)
    month_earnings.append(value)
for j in range(12, month_current, -1):
    value =0
    value = find_month_total(j, year_current-1)
    month_earnings.append(value)
    


# In[ ]:


month_earnings


# In[ ]:


shop_data_frame


# In[ ]:


for i in range(0,12):
    year_month_list[i] = year_month_list[i][0:3]


# In[ ]:


yearly_sailing_report = plt.bar(year_month_list, month_earnings, align='center', edgecolor='bk',color='b',width = 0.7)
plt.xlabel('Months')
plt.ylabel('Sales in Rupee')
title = 'Sales Report' + " (" +str(last_date.year)+"-"+str(start_date.year) +")"
plt.title(title)
plt.legend("₹")
plt.ylim(0,max(month_earnings) + 100)
plt.figure(figsize=(400,20)) #for changing figure size
plt.show()


# # 2. Gender Bar
#     1. Daily Report
#     2. Weekly Report
#     3. Monthly Report
#     4. Yearly Report
# 

# ## 1. Daily Report (Gender Bar)
# Input: No. of Males & Females customers in a day, 
# Output: Gender v/s % Graph

# In[ ]:


start_date = shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(days=0)


# In[ ]:


gender_data_frame = (shop_data_frame['date'] == start_date )


# In[ ]:


gender_data_frame


# In[ ]:


tmp=shop_data_frame.loc[gender_data_frame]


# In[ ]:


tmp


# In[ ]:


total_male=0
total_female=0

for i in range(0,tmp['gender'].count()):
    if shop_data_frame['gender'][i] == 'M':
        total_male +=1
    elif shop_data_frame['gender'][i] == 'F':
        total_female+=1


# In[ ]:


print(total_male,total_female)


# In[ ]:


total_persons = total_male + total_female


# In[ ]:


percentage_male =(total_male/total_persons) * 100
percentage_female = (total_female/total_persons)*100
print(percentage_male,percentage_female)


# In[ ]:


genders = ["Male", "Female"]
ratio = [percentage_male,percentage_female]


# In[ ]:


gender_bar_daily = plt.bar(genders,ratio, 0.2, align='center', color=["blue","red"])
plt.ylim(0,100)
plt.xlim()
plt.xlabel("Gender")
plt.ylabel("%")
title = "Gender Bar" + " (" + str(start_date.day)+"-"+ str(start_date.month)+"-"+ str(start_date.year) + ")"
plt.title(title)
plt.legend("%")
plt.show()


# In[ ]:





# ## 2. Weekly Report (Gender Bar)
# Input: No. of Male & Female customers in a week (seven days), 
# Output: Gender v/s % bar graph 

# In[ ]:


start_date= shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(weeks=1)


# In[ ]:


gender_data_frame = (shop_data_frame['date'] <= start_date )& (shop_data_frame['date']>=last_date)


# In[ ]:


tmp=shop_data_frame.loc[gender_data_frame]


# In[ ]:


total_male=0
total_female=0

for i in range(0,tmp['gender'].count()):
    if shop_data_frame['gender'][i] == 'M':
        total_male +=1
    elif shop_data_frame['gender'][i] == 'F':
        total_female+=1


# In[ ]:


total_persons = total_male + total_female


# In[ ]:


percentage_male=(total_male/total_persons) * 100
percentage_female = (total_female/total_persons)*100
print(percentage_male,percentage_female)


# In[ ]:


genders = ["Male", "Female"]
ratio = [percentage_male,percentage_female]


# In[ ]:


weekly_gender_bar_graph = plt.bar(genders,ratio, 0.2, align='center', color=["blue","red"])
plt.ylim(0,100)
plt.xlim()
plt.xlabel("Gender")
plt.ylabel("%")
title = "Gender Bar" + " (" + str(start_date.day)+"-"+str(start_date.month)+"-"+str(start_date.year)+" to "+str(last_date.day)+"-"+str(last_date.month)+"-"+str(last_date.year)+ ")"
plt.title(title)
plt.legend("%")
plt.show()


# In[ ]:





# ## 3. Monthly Report (Gender Bar)
# Input: No. of Males & Females customers in a month, 
# Outputs: Gender v/s % Graph

# In[ ]:


start_date = shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(months=1)


# In[ ]:


gender_data_frame = (shop_data_frame['date'] <= start_date )& (shop_data_frame['date']>=last_date)


# In[ ]:


gender_data_frame


# In[ ]:


tmp=shop_data_frame.loc[gender_data_frame]


# In[ ]:


tmp


# In[ ]:


total_male=0
total_female=0

for i in range(0,tmp['gender'].count()):
    if shop_data_frame['gender'][i] == 'M':
        total_male +=1
    elif shop_data_frame['gender'][i] == 'F':
        total_female+=1


# In[ ]:


print(total_male,total_female)


# In[ ]:


total_persons = total_male + total_female


# In[ ]:


percentage_male =(total_male/total_persons) * 100
percentage_female = (total_female/total_persons)*100
print(percentage_male,percentage_female)


# In[ ]:


genders = ["Male", "Female"]
ratio = [percentage_male,percentage_female]


# In[ ]:


monthly_gender_bar_graph = plt.bar(genders,ratio, 0.2, align='center', color=["blue","red"])
plt.ylim(0,100)
plt.xlim()
plt.xlabel("Gender")
plt.ylabel("%")
month_list_tmp = ["January","February","March","April","May","June","July", "August", "September", "October", "November", "December"]
title = "Gender Bar" + " (" + str(month_list_tmp[start_date.month-1])+"-"+str(start_date.year) + ")"
plt.title(title)
plt.legend("%")
plt.show()


# In[ ]:





# ## 4. Yearly Report (Gender Bar)
# Inputs: No. of Male & Female customers in a year, 
# Outputs: Gender v/s % Graph

# In[ ]:


start_date = shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(years=1)


# In[ ]:


gender_data_frame = (shop_data_frame['date'] <= start_date )& (shop_data_frame['date']>=last_date)


# In[ ]:


gender_data_frame


# In[ ]:


tmp=shop_data_frame.loc[gender_data_frame]


# In[ ]:


tmp


# In[ ]:


total_male=0
total_female=0

for i in range(0,tmp['gender'].count()):
    if shop_data_frame['gender'][i] == 'M':
        total_male +=1
    elif shop_data_frame['gender'][i] == 'F':
        total_female+=1


# In[ ]:


print(total_male,total_female)


# In[ ]:


total_persons = total_male + total_female


# In[ ]:


percentage_male =(total_male/total_persons) * 100
percentage_female = (total_female/total_persons)*100
print(percentage_male,percentage_female)


# In[ ]:


genders = ["Male", "Female"]
ratio = [percentage_male,percentage_female]


# In[ ]:


yearly_gender_bar_graph = plt.bar(genders,ratio, 0.2, align='center', color=["blue","red"])
plt.ylim(0,100)
plt.xlim()
plt.xlabel("Gender")
plt.ylabel("%")
title = "Gender Bar" + " (" + str(start_date.year) + ")"
plt.title(title)
plt.legend("%")
plt.show()


# In[ ]:





# In[ ]:





# # 3. Pie Chart 
#     1. Daily Report
#     2. Weekly Report
#     3. Monthly Report
#     4. Yearly Report
#  ## Distributor --> Shopkeeper --> Customer

# ## Equation for calculating the Purchase , Discount, and Profit 
# ###             (In reference of shopkeeper)
# #### <font color=blue> Let, x = purchase from distributor (user input)</font> <br>
# #### <font color = blue>     y = discount to customer (user input),</font><br>
# #### <font color = blue>     z = profit to shopkeeper, and </font><br>
# #### <font color = blue>     t = sold to customer (user input)</font><br>
# 
# \begin{align}
# t  =  (x + y + z) \\
# z = t - (x + y)
# \end{align}

# # 1. Daily Report (Pie Chart)
#     Inputs: Product Sold to customer in rupee, Product Purchased from distributor in rupee, and DIscount amount given to customer
#     Outputs: Pie Chart of Purchase v/s Discount v/s Profit

# In[ ]:


shop_data_frame


# In[ ]:


shop_data_frame['actual_price_total'] = shop_data_frame['actual_price'] * shop_data_frame['quantity']


# In[ ]:


start_date = shop_data_frame['date'][0]
end_date = start_date

tmp_df = (shop_data_frame['date'] == start_date)


# In[ ]:


new_df = shop_data_frame.loc[tmp_df]


# In[ ]:


new_df


# In[ ]:


discount_total = new_df['discount'].sum()


# In[ ]:


discount_total


# In[ ]:


actual_total = new_df['actual_price_total'].sum()


# In[ ]:


actual_total


# In[ ]:


sold_total = new_df['product_total'].sum()


# In[ ]:


sold_total


# In[ ]:


profit_total = sold_total - (actual_total + discount_total)


# In[ ]:


profit_total


# In[ ]:


discount_percentage = (discount_total / sold_total) * 100
actual_percentage = (actual_total/ sold_total) * 100
profit_percentage = (profit_total / sold_total) * 100
sold_total_tmp = (profit_total+actual_total)*100/sold_total


# In[ ]:


print(discount_percentage, actual_percentage, profit_percentage,sold_total_tmp)


# In[ ]:





# In[ ]:


labels1 = ['Profit','Purchase','Discounts']
percentages1 =[profit_percentage,actual_percentage,discount_percentage]

explode1 = (0,0,0); # only explode the 2nd slice (i.e 'Purchase')

color1 = ['gold','yellowgreen','lightcoral','lightskyblue']

daily_pie_chart, (ax1,ax2) = plt.subplots(1,2);
title = "Pie Chart " +"("+ str(start_date.day) +"-" + str(start_date.month)+"-" + str(start_date.year) +")"
st = daily_pie_chart.suptitle(title, fontsize="x-large")

plt.subplots_adjust(left =0)
ax1.pie(percentages1, explode=explode1, labels=labels1,colors=color1,autopct='%1.1f%%',pctdistance=0.8,shadow=True,radius = 1.2,startangle=29)
ax1.set_title('Purchase v/s Profit v/s Discount')
ax1.axis('equal')
labels2 =['Sales','Discount']
percentages2 = [sold_total_tmp,discount_percentage]
explode2=(0,0)
color2 = ['yellowgreen','lightcoral']
ax2.pie(percentages2,explode = explode2, labels = labels2, colors = color2, autopct = '%1.1f%%', pctdistance=0.8,shadow = True ,radius=1.2, startangle=45
       )
ax2.set_title('Sales v/s Discount',pad=45)
plt.tight_layout()
plt.show()


# In[ ]:





# # 2. Weekly Report (Pie Chart)
#     Inputs: particular week data of discount, actual price, and sold price
#     Outps: Pie Chart of Profit vs Discounts vs Purchase, and Sold vs Discount

# In[ ]:


start_date = shop_data_frame['date'][0]
end_date = start_date - pd.DateOffset(weeks=1)
print(start_date, " to ",end_date)


# In[ ]:


tmp_df = (shop_data_frame['date'] <= start_date) & (shop_data_frame['date'] >=end_date)


# In[ ]:


new_df = shop_data_frame.loc[tmp_df]


# In[ ]:


new_df


# In[ ]:


discount_total = new_df['discount'].sum()
actual_price_total = new_df['actual_price_total'].sum()
sold_total = new_df['product_total'].sum()
profit_total = sold_total - (actual_price_total + discount_total)
sold = profit_total + actual_price_total
print(discount_total,actual_price_total,sold_total, profit_total," and ",sold)


# In[ ]:


discount_percentage = (discount_total/sold_total)*100
profit_percentage = (profit_total/sold_total) * 100
actual_percentage = (actual_price_total/sold_total) * 100
sold_percentage = profit_percentage + actual_percentage
print(discount_percentage,", ", profit_percentage,", ",actual_percentage,"and ", sold_percentage)


# In[ ]:


labels1 = ['Profit','Purchase','Discount']
percentages1 =[profit_percentage,actual_percentage,discount_percentage]

explode1 = (0,0,0); # only explode the 2nd slice (i.e 'Purchase')

color1 = ['gold','yellowgreen','lightcoral','lightskyblue']

daily_pie_chart, (ax1,ax2) = plt.subplots(1,2);

plt.subplots_adjust(left =0)
ax1.pie(percentages1, explode=explode1, labels=labels1,colors=color1,autopct='%1.1f%%',pctdistance=0.8,shadow=True,radius = 1.2,startangle=29)
ax1.set_title('Purchase v/s Profit v/s Discount')
title = "Pie Chart (" + str(start_date.day) +"-" + str(start_date.month) + "-" + str(start_date.year) + " to " + str(end_date.day) + "-" + str(end_date.month) +"-" + str(end_date.year)+")"
st = daily_pie_chart.suptitle(title, fontsize="x-large")
ax1.axis('equal')
labels2 =['Sales','Discount']
percentages2 = [sold_percentage,discount_percentage]
explode2=(0,0)
color2 = ['yellowgreen','lightcoral']
ax2.pie(percentages2,explode = explode2, labels = labels2, colors = color2, autopct = '%1.1f%%', pctdistance=0.8,shadow = True ,radius=1.2, startangle=45
       )
ax2.set_title('Sales v/s Discount',pad=43)
plt.tight_layout()
plt.show()


# In[ ]:





# # 3. Monthly Report (Pie Chart)
#     Inputs: Monthly discounts, actual price, and sold price
#     Outputs: Pie Chart on Purchase vs Profit vs Discounts, and Sold vs Discount

# In[ ]:


start_date = shop_data_frame['date'][0] # starting date from which we will look at data
end_date = start_date - pd.DateOffset(months=1) # ending date till we will look at data


# In[ ]:


tmp_df = (shop_data_frame['date']<=start_date) & ( shop_data_frame['date']>=end_date)


# In[ ]:


new_df = shop_data_frame.loc[tmp_df]


# In[ ]:


new_df


# In[ ]:


discount_total = new_df['discount'].sum()
sold_total = new_df['product_total'].sum()
actual_total =new_df['actual_price_total'].sum()
profit_total = sold_total - (actual_total+discount_total)
sales_total = actual_total + profit_total
print(discount_total,sold_total,actual_total,profit_total,sales_total)


# In[ ]:


discount_percentage = (discount_total / sold_total)*100
actual_percentage= (actual_total/sold_total) * 100
profit_percentage = (profit_total/sold_total) * 100
sales_percentage =actual_percentage + profit_percentage
print(discount_percentage,actual_percentage,profit_percentage,sales_percentage)


# In[ ]:


labels1 = ['Profit','Purchase','Discount']
percentages1 =[profit_percentage,actual_percentage,discount_percentage]

explode1 = (0,0,0); # only explode the 2nd slice (i.e 'Purchase')

color1 = ['gold','yellowgreen','lightcoral','lightskyblue']

daily_pie_chart, (ax1,ax2) = plt.subplots(1,2);

plt.subplots_adjust(left =0)
ax1.pie(percentages1, explode=explode1, labels=labels1,colors=color1,autopct='%1.1f%%',pctdistance=0.8,shadow=True,radius = 1.2,startangle=29)
ax1.set_title('Purchase v/s Profit v/s Discount')
title = "Pie Chart (" + str(start_date.day) +"-" + str(start_date.month) + "-" + str(start_date.year) + " to " + str(end_date.day) + "-" + str(end_date.month) +"-" + str(end_date.year)+")"
st = daily_pie_chart.suptitle(title, fontsize="x-large")
ax1.axis('equal')
labels2 =['Sales','Discount']
percentages2 = [sales_percentage,discount_percentage]
explode2=(0,0)
color2 = ['yellowgreen','lightcoral']
ax2.pie(percentages2,explode = explode2, labels = labels2, colors = color2, autopct = '%1.1f%%', pctdistance=0.8,shadow = True ,radius=1.2, startangle=45
       )
ax2.set_title('Sales v/s Discount',pad=43)
plt.tight_layout()
plt.show()


# In[ ]:





# # 4. Yearly Report (Pie Chart)
#     Inputs: Yearly discount, profit, actual price
#     Outputs: Pie Chart on Profit vs Discount vs Purchase, and Sales vs Discount

# In[ ]:


start_date = shop_data_frame['date'][0]
end_date = start_date - pd.DateOffset(years=1)
print(start_date, end_date)


# In[ ]:


tmp_df = (shop_data_frame['date']<= start_date) &(shop_data_frame['date']>=end_date)


# In[ ]:


tmp_df


# In[ ]:


new_df = shop_data_frame.loc[tmp_df]


# In[ ]:


new_df


# In[ ]:


discount_total = new_df['discount'].sum()
actual_total = new_df['actual_price_total'].sum()
sold_total = new_df['product_total'].sum()
profit_total = sold_total - (actual_total+discount_total)
print(discount_total,actual_total,sold_total,profit_total)


# In[ ]:


discount_percentage = (discount_total/sold_total) * 100
actual_percentage = (actual_total/sold_total) * 100
profit_percentage  = (profit_total/sold_total) * 100
sales_percentage = actual_percentage + profit_percentage
print(discount_percentage,actual_percentage,profit_percentage,sales_percentage)


# In[ ]:


labels1 = ['Profit','Purchase','Discount']
percentages1 =[profit_percentage,actual_percentage,discount_percentage]

explode1 = (0,0,0); # only explode the 2nd slice (i.e 'Purchase')

color1 = ['gold','yellowgreen','lightcoral','lightskyblue']

daily_pie_chart, (ax1,ax2) = plt.subplots(1,2);

plt.subplots_adjust(left =0)
ax1.pie(percentages1, explode=explode1, labels=labels1,colors=color1,autopct='%1.1f%%',pctdistance=0.8,shadow=True,radius = 1.2,startangle=29)
ax1.set_title('Purchase v/s Profit v/s Discount')
title = "Pie Chart (" + str(start_date.day) +"-" + str(start_date.month) + "-" + str(start_date.year) + " to " + str(end_date.day) + "-" + str(end_date.month) +"-" + str(end_date.year)+")"
st = daily_pie_chart.suptitle(title, fontsize="x-large")
ax1.axis('equal')
labels2 =['Sales','Discount']
percentages2 = [sales_percentage,discount_percentage]
explode2=(0,0)
color2 = ['yellowgreen','lightcoral']
ax2.pie(percentages2,explode = explode2, labels = labels2, colors = color2, autopct = '%1.1f%%', pctdistance=0.8,shadow = True ,radius=1.2, startangle=45
       )
ax2.set_title('Sales v/s Discount',pad=43)
plt.tight_layout()
plt.show()


# In[ ]:





# # 3. Heat Map
#     a. Daily Report
#     b. Weekly Report
#     c. Monthly Report
#     d. Yearly Report

# In[ ]:


# modules for the heat map: we will  prefer seaborn becaue, It has better visualization
import seaborn as sns
import pandas as pd
import numpy as np


# # 1. Daily Report
#     Inputs: Items vs quantity
#     Outputs: Heat map of items vs items' quantity vs Date

# In[ ]:


shop_data_frame


# In[ ]:


particular_date = shop_data_frame['date'][0]
print(particular_date)


# In[ ]:


tmp_df = (shop_data_frame['date'] == date)


# In[ ]:


new_df = shop_data_frame.loc[tmp_df]


# In[ ]:


new_df


# In[ ]:


new_df


# In[ ]:


new_df['product_group_quantity'] = new_df.groupby(['items','date'])['quantity'].transform('sum')


# In[ ]:


new_df


# In[ ]:


new_items = []
new_quantity =[]
for i in range(0, new_df['items'].size,1):
    new_items.append(str(new_df['items'][i]))
    new_quantity.append(int(new_df['product_group_quantity'][i]))


# In[ ]:


new_items


# In[ ]:


new_quantity


# In[ ]:


# library
import seaborn as sns
import pandas as pd
import numpy as np
 
# Create a dataset (fake)
df = pd.DataFrame(new_quantity, columns=new_items,index=["01/01/2019"])
    #colum[1]=  
          
p1=sns.set_style("ticks")
plt.figure(figsize=(8,8))
p1 = sns.heatmap(df,cmap ="RdYlGn", linewidths=2,annot=True,annot_kws={"size": 180},linecolor="black")
plt.xlabel("Products")
plt.ylabel("Date")
plt.savefig('daily_heat_map.png',format='png',dpi=1100)


# In[ ]:





# # 2. Weekly Report (Heat Map)
#     Inputs: Weekly Data of Discount, Actual Price, and Sold Price
#     Outputs: Heat Map between Quantity vs Items vs Dates

# In[ ]:


start_date = shop_data_frame['date'][0]
end_date = start_date -pd.DateOffset(weeks=1)
print(start_date,end_date)


# In[ ]:


tmp_df = (shop_data_frame['date']<= start_date) & (shop_data_frame['date']>end_date)


# In[ ]:


new_df = shop_data_frame.loc[tmp_df]
new_df['dates'] = new_df['shop_name']
for i in range(0, new_df['date'].size,1):
    new_df['dates'][i] = str(new_df['date'][i].day) + "-" +str(new_df['date'][i].month) + "-" + str(new_df['date'][i].year)


# In[ ]:


new_df


# In[ ]:


new_df['product_group_quantity_daily'] = shop_data_frame.groupby(['items','date'])['quantity'].transform('sum')
new_df.index = new_df.index[0:12]


# In[ ]:


table_df = pd.pivot_table(new_df, values=['quantity'], index=['dates'], columns=['items'], fill_value=0, margins=False, dropna=True, margins_name='All')


# In[ ]:


table_df
table_df.columns = table_df.columns.droplevel([0])


# In[ ]:


table_df


# In[ ]:


table_df.sort_index(axis=0,inplace=True)


# In[ ]:


table_df


# In[ ]:


days =[]
print(start_date)
tmp_date = shop_data_frame['date'][0]
for i in range(0, 7,1):
    string = str(tmp_date.day)+"-" +str(tmp_date.month) +"-" + str(tmp_date.year)
    days.append(string)
    tmp_date -= pd.DateOffset(days=1)   
days


# In[ ]:


rt, ct = table_df.shape
table_df
for i in range(rt,7 , 1):
    table_df.loc[len(table_df)] = 0
table_df


# In[ ]:


days
print(table_df.shape[0])
temp = 6
for i in range(0, 7,1):
    it_is_there = False
    for j in range(0,7,1):
        if days[i] == table_df.index[j]:
            it_is_there = True
            break;
    if not it_is_there:
        table_df.rename(index= {temp: days[i]}, inplace = True)
        temp = temp - 1
    else:
        continue     
table_df


# In[ ]:


table_df =table_df.reindex(days,fill_value=0)


# In[ ]:


table_df


# In[ ]:


weekly_heat_map=sns.set_style("ticks")
plt.figure(figsize=(30,30))
sns.set(font_scale= 5)
weekly_heat_map= sns.heatmap(table_df,cmap ="RdYlGn",robust=False, vmin=0,linewidths=2,annot=True,annot_kws={"size": 60},linecolor="black")
weekly_heat_map.set_xticklabels(table_df.columns,rotation=52, ha='right')
weekly_heat_map.set_yticklabels(table_df.index,rotation=0, ha='right')
plt.xlabel("Products")
plt.ylabel("Dates")
plt.savefig('weekly_heat_map.png',format='png',dpi=1000)


# In[ ]:





# # 3. Monthly Report (Heat Map)
#     Inputs: Items of month & their quantity with respect to date
#     Outpus: Heat Map of Items vs quantity vs date

# In[ ]:


shop_data_frame


# In[ ]:


start_date = shop_data_frame['date'][0]
end_date = start_date - pd.DateOffset(months=1)
print(start_date,end_date)


# In[ ]:


logic_tmp = (shop_data_frame['date'] <= start_date) & (shop_data_frame['date']>end_date)


# In[ ]:


splitted_df = shop_data_frame.loc[logic_tmp]


# In[ ]:


splitted_df


# In[ ]:


splitted_df['product_group_quantity_daily'] = splitted_df.groupby(['items','date'])['quantity'].transform('sum')
new_df


# In[ ]:





# In[ ]:


'''
We will use last value as our current date & time
'''
current_date =start_date
current_month = current_date.month
last_date =current_date - pd.DateOffset(days=current_date.day) + pd.DateOffset(months=1)
start_date = current_date - pd.DateOffset(days=current_date.day)
total_days = (last_date-start_date).days
month_days_list =[[1,7],[8,14],[15,21],[22,28]]
monthly_sailings_new=["1-7","8-14","15-21","21-28"]
if total_days==29:
    month_days_list.append([29])
    monthly_sailings_new("29")
elif total_days==30:
    month_days_list.append([29,30])
    monthly_sailings_new.append("29-30")
elif total_days==31:
    month_days_list.append([29,31])
    monthly_sailings_new.append("29-31")


# In[ ]:


month_days_list


# In[ ]:


start_date = splitted_df['date'][0]
mid_date = start_date
mid_date -= pd.DateOffset(weeks=1)
splitted_df['tag'] = "Wait"


# In[ ]:


logic_1 = (splitted_df['date'] <= start_date) & (splitted_df['date'] > mid_date)
df_1 = splitted_df.loc[logic_1]
df_1['pmr'] = df_1.groupby(['items'])['quantity'].transform('sum')
df_1['tag'] = monthly_sailings_new[0]


start_date = mid_date
mid_date -= pd.DateOffset(weeks=1)
mid_date -=pd.DateOffset(weeks=1)
logic_2 = (splitted_df['date'] <= start_date) & (splitted_df['date'] > mid_date)
df_2 = splitted_df.loc[logic_2]
df_2['pmr'] = df_2.groupby(['items'])['quantity'].transform('sum')
df_2['tag'] = monthly_sailings_new[1];

start_date = mid_date
mid_date  -= pd.DateOffset(weeks=1)
logic_3 = (splitted_df['date'] <= start_date) & (splitted_df['date'] > mid_date)
df_3 = splitted_df.loc[logic_3]
df_3['pmr'] = df_3.groupby(['items'])['quantity'].transform('sum')
df_3['tag'] = monthly_sailings_new[2];

start_date = mid_date
mid_date -= pd.DateOffset(weeks=1)
logic_4 = (splitted_df['date'] <= start_date) & (splitted_df['date'] > mid_date)
df_4 = splitted_df.loc[logic_4]
df_4['pmr'] = df_4.groupby(['items'])['quantity'].transform('sum')
df_4['tag'] = monthly_sailings_new[3];

start_date = mid_date
mid_date -= pd.DateOffset(weeks=1)
logic_5 = (splitted_df['date'] <= start_date) & (splitted_df['date'] > mid_date)
df_5 = splitted_df.loc[logic_5]
df_5['pmr'] = df_5.groupby(['items'])['quantity'].transform('sum')
df_5['tag'] = monthly_sailings_new[4];


# In[ ]:


clean_df = pd.concat([df_1, df_2, df_3, df_4])


# In[ ]:


clean_df


# In[ ]:


clear_df = pd.pivot_table(clean_df, values=['pmr'], index=['tag'], columns=['items'], fill_value=0, margins=False, dropna=True, margins_name='All')


# In[ ]:


clear_df
clear_df.columns = clear_df.columns.droplevel([0])


# In[ ]:


clear_df


# In[ ]:


"""r_t, c_t = clear_df.shape
r = int(r_t)
c = int(c_t)
empty_list = []
for i in range(0, c,1):
    empty_list.append(0)
for i in range(0,len(monthly_sailings_new),1):
    is_it_there_or_not=-1
    for j in range(0, r,1):
        if clear_df.index[j] == monthly_sailings_new[i]:
            is_it_there_or_not=1
            break;
    if(is_it_there_or_not == 1):
        continue
    elif(is_it_there_or_not==-1):
        clear_df.append(empty_list,ignore_index = True)
        clear_df.rename(index = {clear_df.shape[0]:monthly_sailings_new[i]})
        
        
    
        
            """


# In[ ]:


clear_df


# In[ ]:





# In[ ]:


monthly_sailings_new


# In[ ]:


rt, ct = clear_df.shape
clear_df
for i in range(rt,5 , 1):
    clear_df.loc[len(clear_df)] = 0
clear_df


# In[ ]:





# In[ ]:





# In[ ]:


monthly_sailings_new
print(clear_df.shape[0])
temp = 4
for i in range(0, 5,1):
    it_is_there = False
    for j in range(0,5,1):
        if monthly_sailings_new[i] == clear_df.index[j]:
            it_is_there = True
            break;
    if not it_is_there:
        clear_df.rename(index= {temp: monthly_sailings_new[i]}, inplace = True)
        temp = temp - 1
    else:
        continue     
clear_df


# In[ ]:


clear_df =clear_df.reindex(monthly_sailings_new,fill_value=0)


# In[ ]:


clear_df


# In[ ]:


monthly_heat_map=sns.set_style("ticks")
plt.figure(figsize=(30,30))
sns.set(font_scale= 5)
weekly_heat_map= sns.heatmap(clear_df,cmap ="RdYlGn",robust=False, vmin=0,linewidths=2,annot=True,annot_kws={"size": 60},linecolor="black")
weekly_heat_map.set_xticklabels(clear_df.columns,rotation=52, ha='right')
weekly_heat_map.set_yticklabels(clear_df.index,rotation=0, ha='right')
plt.xlabel("Products")
plt.ylabel("Duration")
plt.savefig('monthly_heat_map.png',format='png',dpi=1000)


# In[ ]:





# # 4. Yearly Report (Heat Map)
#     Inputs: Yearly data of items, dates, and product quantity
#     Outputs: Heatmap items vs dates vs product quantity

# In[ ]:


shop_data_frame


# In[ ]:


start_date = shop_data_frame['date'][0]
end_date = start_date - pd.DateOffset(years=1)
print(start_date, end_date)


# In[ ]:


logic_df= (shop_data_frame['date'] <=start_date) & (shop_data_frame['date'] > end_date)
logic_df


# In[ ]:


splitted_df = shop_data_frame.loc[logic_df]


# In[ ]:


splitted_df


# In[ ]:


splitted_df['group_by_month_product'] = splitted_df.groupby(['items','month','year'])['quantity'].transform('sum')


# In[ ]:


splitted_df


# In[ ]:


heat_map_pivot_table = pd.pivot_table(splitted_df, values = 'group_by_month_product', index = 'month', columns='items',fill_value=0)
heat_map_pivot_table


# In[ ]:


rt, ct = heat_map_pivot_table.shape
heat_map_pivot_table
for i in range(rt, 11 , 1):
    heat_map_pivot_table.loc[len(heat_map_pivot_table)] = 0


# In[ ]:


heat_map_pivot_table


# In[ ]:


start_date = shop_data_frame['date'][0]
last_date = start_date - pd.DateOffset(years=1)
year_month= shop_data_frame['month'][0]
month_list = ["January","February","March","April","May","June","July", "August", "September", "October", "November", "December"]

year_month_index = month_list.index(year_month)
year_month_list=[]
for i in range(year_month_index, -1,-1):
    year_month_list.append(month_list[i])
for i in range(11,year_month_index, -1):
    year_month_list.append(month_list[i])
heat_map_pivot_table.fillna(0)
heat_map_pivot_table


# In[ ]:


year_month_list
temp=11
for i in range(0, 12,1):
    it_is_there = False
    for j in range(0, heat_map_pivot_table.shape[0],1):
        if year_month_list[i] == heat_map_pivot_table.index[j]:
            it_is_there = True
    if not it_is_there:
        heat_map_pivot_table.rename(index= {temp: year_month_list[i]}, inplace = True)
        temp = temp - 1
    else:
        continue     


# In[ ]:


# for particular index of the month
heat_map_pivot_table =heat_map_pivot_table.reindex(year_month_list,fill_value=0)


# In[ ]:


heat_map_pivot_table


# In[ ]:


yearly_heat_map=sns.set_style("ticks")
plt.figure(figsize=(30,30))
sns.set(font_scale= 5)
yearly_heat_map= sns.heatmap(heat_map_pivot_table,cmap ="RdYlGn",robust=False, vmin=0,linewidths=2,annot=True,annot_kws={"size": 60},linecolor="black")
yearly_heat_map.set_xticklabels(heat_map_pivot_table.columns,rotation=52, ha='right')
yearly_heat_map.set_yticklabels(heat_map_pivot_table.index,rotation=0, ha='right')
plt.xlabel("Products")
plt.ylabel("Months")
yearly_heat_map.set_title(str(end_date.year) + "-" + str(start_date.year))
plt.savefig('yearly_heat_map.png',format='png',dpi=1000)


# In[ ]:


# Gauge Meter

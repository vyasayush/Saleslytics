#!/usr/bin/env python
# coding: utf-8

# # Retrieving Real-Time Data from Firebase(Google) 
# 

# In[1]:


from firebase import firebase  #firebase data retrieving code #live
firebase = firebase.FirebaseApplication('https://udaipur-vibes-230910.firebaseio.com/', None)
result = firebase.get('/shop', None)
result 
type(result)


# In[2]:


import json
import numpy as np
import json
import pandas as pd
from pandas.io.json import json_normalize


# In[3]:


df=pd.DataFrame.from_dict(result)
type(df)


# In[4]:


df=df.T


# In[5]:


df


# # Documentation of @pandas.to_numeric(arg, erros='raise')

# pandas.to_numeric
# pandas.to_numeric(arg, errors='raise')
# Convert argument to a numeric type.
# 
# Parameters:	
# arg : list, tuple or array of objects, or Series
# 
# errors : {‘ignore’, ‘raise’, ‘coerce’}, default ‘raise’
# 
# If ‘raise’, then invalid parsing will raise an exception
# If ‘coerce’, then invalid parsing will be set as NaN
# If ‘ignore’, then invalid parsing will return the input
# Returns:	
# ret : numeric if parsing succeeded.
# 
# Return type depends on input. Series if Series, otherwise ndarray
# 
# Examples
# 
# Take separate series and convert to numeric, coercing when told to
# 
# >>> import pandas as pd
# >>> s = pd.Series(['1.0', '2', -3])
# >>> pd.to_numeric(s)
# >>> s = pd.Series(['apple', '1.0', '2', -3])
# >>> pd.to_numeric(s, errors='ignore')
# >>> pd.to_numeric(s, errors='coerce')

# In[6]:


df.sort_values(by='date',inplace=True, ascending=False)
q=pd.to_numeric(df['Quantity'],errors='coerce')
p=pd.to_numeric(df['price'],errors='coerce') # to_numeric() function to change the string into int


# In[ ]:


df['sold_by_retailer']=q*p
type(df['sold_by_retailer'])


# In[ ]:


df


# In[ ]:


df['day']=pd.to_datetime(df['date'],format="%Y/%m/%d")
df['day']


# In[ ]:


data['day_of_week'] = pd.Series.dt.day_name()


# In[ ]:


data['days']=pd.to_datetime(data['date'],format="%Y/%m/%d")
data['days']

data['day_of_week'] = data['days'].dt.day_name()


# In[ ]:


data


# In[ ]:



data


# # Weekly Report

# In[ ]:


x=["Sun","Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
y=[30,40,55,50,70,45,40,60]
#x_w=[raw[-1:-8]];
#y_w=(prices[-1:-8]);
p1 = plt.bar(x,y)
plt.xlabel('Days')
plt.ylabel('Sales')
plt.title('Weekly Report')
plt.legend("S")
plt.ylim(0,100)
plt.show()


# # Gener Bar

# In[ ]:


x=["Male","Female"];
y=[70,30];
p2=plt.bar(x,y,0.2,align='center',color=["blue", "red"]);
plt.ylim(0,100);
plt.xlim();
plt.xlabel("Gender");
plt.ylabel("%");
plt.title("Gender Bar");
plt.legend("%");
plt.show();


# # Pie Chart

# In[ ]:


import matplotlib.pyplot as plt
#pie chart, where the slices will be ordered and plotted  counter-clockwise:
labels = ['Profit', 'Purchase', 'Discounts']
sizes = [12,82,6];
explode = (0.4,0,0.3); #only "explode" the 2nd slice (i.e. 'Purchase')
color=['gold','yellowgreen','lightcoral','lightskyblue']
fig1, ax1 = plt.subplots();
ax1.pie(sizes, explode=explode, labels=labels, colors=color, autopct='%1.1f%%', shadow=True, startangle= 23)
ax1.axis('equal') #Equal aspect ratio ensures that pie is drawn as a circle
plt.show()


# # Heat Map

# In[ ]:


# library
import seaborn as sns
import pandas as pd
import numpy as np
 
# Create a dataset (fake)
df = pd.DataFrame([
    [32,28,25,24,20],
    [19,17,16,16,16],data:image/png;base64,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
    [16,15,15,15,14],
    [14,14,14,13,13],
    [13,12,12,11,11],
    [10,10,7,6,0]
], columns=["Milk","Pen","Text Book","Power Vita","Pepsi"])
    #colum[1]=
          # ["01/01/2019","02/01/2019","03/01/2019","04/01/2019","05/01/2019","06/01/2019"]
# Default heatmap: just a visualization of this square matrix
p1=sns.set_style("ticks")
p1 = sns.heatmap(df,cmap ="RdYlGn",linewidths=1,linecolor="black",annot=True)


# # Gauge Meter

# In[8]:


"""
Copyright (C) 2018 FireEye, Inc., created by Andrew Shay. All Rights Reserved.
"""
import PIL

from PIL import Image

percent = 60  # Percent for gauge
output_file_name = 'new_gauge_meter.png'

# X and Y coordinates of the center bottom of the needle starting from the top left corner
# of the image
x = 825
y = 825
loc = (x, y)

percent = percent / 100
rotation = 180 * percent  # 180 degrees because the gauge is half a circle
rotation = 90 - rotation  # Factor in the needle graphic pointing to 50 (90 degrees)

dial = Image.open('needle.png')
dial = dial.rotate(rotation, resample=PIL.Image.BICUBIC, center=loc)  # Rotate needle

gauge = Image.open('dial.png')
gauge.paste(dial, mask=dial)  # Paste needle onto gauge
gauge.save(output_file_name)
gauge.show()


# <img src="new_gauge_meter.png">

# # Real-Time Tracker

# In[ ]:


import numpy as np
import matplotlib.pyplot as plt
get_ipython().run_line_magic('matplotlib', 'inline')
y1=[10,12,14,8,1,10,3,19,10,20];
x1=["8AM","9AM","10AM","11AM","12PM","1PM","2PM","3PM","4PM","5PM"]
plt.subplot(2,1,1)
plt.plot(x1,y1,'+-')
plt.ylim(-5,25,0.5)
plt.xlim(0,12)
plt.title('Real-Time Sales')
plt.ylabel('Sales')
plt.xlabel('Hours')


# In[ ]:





# In[ ]:




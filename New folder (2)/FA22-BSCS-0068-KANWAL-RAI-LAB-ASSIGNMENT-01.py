#!/usr/bin/env python
# coding: utf-8

# In[6]:


import pandas as pd


# In[8]:


dataFrame=pd.DataFrame([['Shaheer','Saad'],['Kanwal','Sohaib']],
                        index=['1','2'],
                        columns=['Name','Names'])


# In[9]:


print(dataFrame)


# In[10]:


import numpy as np


# In[11]:


df = pd.DataFrame(np.random.rand(100,3),columns=['Column1','Column2','Column3'])


# In[12]:


df


# In[16]:


Dic={"Class": [1,2,3,4,5,5],"Students":[1,2,3,4,5,6]}


# In[17]:


Dic


# In[18]:


display(Dic)


# In[22]:


thisdict = {
    "Brand" : "Ford",
    "Model" : "Mustang",
    "Year" : 1964
}


# In[24]:


print(thisdict)


# In[27]:


Dict={"Class": [1,2,3,4,5,5],"Students":[1,2,3,4,5,6]}
d=pd.DataFrame(Dict)
d


# In[28]:


d=pd.DataFrame(Dict)


# In[29]:


d


# In[32]:


load= pd.read_csv("C:\\Users\\fa22-bscs-0014\\Desktop\\abc.csv")


# In[34]:


load


# In[37]:


df.head()


# In[38]:


df.tail()


# In[39]:


df.head(20)


# In[40]:


df.tail(20)


# In[43]:


df.describe()


# In[45]:


df.describe()


# In[47]:


df.info()


# In[ ]:





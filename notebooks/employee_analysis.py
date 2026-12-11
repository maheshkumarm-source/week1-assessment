#!/usr/bin/env python
# coding: utf-8

# # employee Data analysis
# ## project overview
# 
# this project analysis employees data using pandas
# #
# objectives
# -load emplyee data
# -analyze salary information
# -find department details
# -identify chennai employees

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load employee dataset
df = pd.read_csv("../data/employees.csv")

# Display first 5 rows
print(df.head())

# Dataset information
print(df.info())

# Statistical summary
print(df.describe())

# Find Chennai employees
chennai = df[df["city"] == "Chennai"]
print("\nChennai Employees:")
print(chennai)

# Department count
print("\nDepartment Count:")
print(df["department"].value_counts())

# Average salary
print("\nAverage Salary:")
print(df["salary"].mean())


# In[2]:


get_ipython().run_line_magic('time', 'df["salary"].mean()')


# In[3]:


df.groupby("department")["salary"].mean().plot(
    kind="bar",
    title="Average Salary by Department"
)

plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.show()


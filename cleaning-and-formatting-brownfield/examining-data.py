# This is examine the dataset and see how the data is structured
# Seeing some common values, get mean, frequency, etc.

# Really standard data science libraries in python
import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
import seaborn
import datetime

import os # This is just to navigate in between folders


# We will try both methods 1. using the os library to move to the folder to get the data or 2. get the filepath
# for the data

# Then move to the folder with the data and load it in via pandas
os.chdir("data")

# This proves that we changed the directory
print(os.getcwd())

# We'll go back to the original folder, and use the filepath
os.chdir("..")
df = pd.read_csv("./data/Brownfield_Areas.csv")

# Gets the shape of the data
print(df.shape)

# Shows first ten instances
print(df.head(10))

# Uses common summary statistics for each column (variable)
print(df.describe())

print(df.info())

# This is to display the frequency of different values in each of these columns
# This is to check for duplicates with different casings
print("METHOD: ")
print(df['METHOD'].value_counts())

print("AREA_NAME: ")
print(df['AREA_NAME'].value_counts())

print("USERNAME: ")
print(df['USERNAME'].value_counts())

print('SOURCE: ')
print(df['SOURCE'].value_counts())

# One of the first issues that I would like fix is the dates that are in the dataset
# Because, when I downloaded the dataset as a csv file, the times got erased, no infor
# So I will update the dates to a Date Time format object, with just the dates


df["DATESTAMP"] = pd.to_datetime(df["DATESTAMP"]).dt.date


df["RESOLUTION_DATE"] = pd.to_datetime(df["RESOLUTION_DATE"]).dt.date


print(df["RESOLUTION_DATE"])

# FINISHED THE REFORMATTING OF THE DATES 
# All we have left to do, Standardizing names and Refining the schema to handle multiple user names

# To save the progress of the dataset, I will save the updated dataset as another csv file
df.to_csv("./data/Browfield_Areas_Edit_1.csv")

# I will begin by standardizing the casing of the METHOD column
df["METHOD"] = df["METHOD"].str.upper()

# Saving progess
df.to_csv("./data/Browfield_Areas_Edit_2.csv")

# We drastically lowered them number of the different methods, we have to figure out the rest
# Through constructing the schema of the SQL Database
print("METHOD: ")
print(df['METHOD'].value_counts())


# For the source names, this proved to be rather challenging
# This is because I had to clearly determine what were the goals for formatting the data
# Because I wanted the data to be consistent for analysis, Standardizing the 
# Source were important to because city of tampa and the city of tampa are the same source
# So casing does not matter, however the areas are different, I will experiment with the casing 
# For them
df["SOURCE"] = df["SOURCE"].str.upper()


# FIX THIS MESS MAKE IT CONSITENT, MAYBE EVEN CHANGE the things manually
# If city in the source word and the is not in the sourc word add the to the beginning of the word
contains_the_word_city =  df["SOURCE"].str.contains('CITY')
contains_the_word_board =  df["SOURCE"].str.contains('BOARD')
no_contains_the = ~df["SOURCE"].str.contains('THE')
contains_the_word_city_council =  df["SOURCE"].str.contains('CITY COUNCIL')

# Now adding the 
combined =  no_contains_the & (contains_the_word_board | contains_the_word_city | contains_the_word_city_council)

df.loc[combined, "SOURCE"] =  'THE ' +  df.loc[combined, "SOURCE"] 

# This is to find the length of words in the string to identify them
word_count = df['SOURCE'].str.split().str.len()

# If the string list has only one word, show the list of it
print(df[word_count < 2])

# It all just says Ocala, so replace OCALA with THE CITY OF OCALA
df["SOURCE"] = df["SOURCE"].replace('OCALA', 'THE CITY OF OCALA')


# Check the amount of sources
print('SOURCE: ')
print(df['SOURCE'].value_counts())

# Saving progess
df.to_csv("./data/Browfield_Areas_Edit_3.csv")

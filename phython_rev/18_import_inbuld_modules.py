# import examples

import math # importing math module

print(math.pi)

import random # importing random module

print(random.randint(1, 10))

import os # importing os module

print(os.getcwd()) # get current working directory

import sys # importing sys module

print(sys.argv) # print command line arguments

import datetime # importing datetime module

print(datetime.datetime.now()) # print current date and time

# importing json module

import json 

data = '{"name": "John", "age": 30, "city": "New York"}' # json string

parsed_data = json.loads(data) # parse json string to python dictionary

print(parsed_data["name"]) # print name from parsed data

print(parsed_data["age"]) # print age from parsed data

# importing requests module

import requests

response = requests.get("https://api.github.com") # send get request to github api

print(response.status_code) # print status code of response

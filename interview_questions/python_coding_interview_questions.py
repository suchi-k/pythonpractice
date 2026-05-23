""" 
Question:1 
Get the output from the given input in below format

ip = "aaaaabbbbbccccddd"
op = "5a5b4c3d"
"""
from collections import Counter

def format_op(ip):
    """ brute force step-by-step"""
    d = Counter(ip)
    output = []
    for i,val in d.items():
        output.append((str(val)+i)) 
    # print(output)
    test1 = ''.join(output)
    return test1

print(format_op("aaaaabbbbbccccddd"))

'''what is garabage collections 
what is decorators
what is oops
what is polymoprism
what is abstract class
what is put and patch
what is sub_query
what is r+ and w+
what is forloop and while loop
what is break and continue
we can write primenumbers in code 
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

# Test the function
print(is_prime(5))   # Output: True
print(is_prime(10))  # Output: False

(or)

def print_primes(limit):
    for num in range(2, limit + 1):
        if is_prime(num):
            print(num, end=' ')

print_primes(50)


how to write decorators
what is left join'''
'''which orm is used

Django ORM, sqlAlchemy

which lambda are we used 
how to merge two dictionaries
dict1 = {'a': 10, 'b': 20, 'c': 30}
dict2 = {'b': 5, 'c': 15, 'd': 25}

merged_dict = {}

# Add keys from dict1
for key in dict1:
    merged_dict[key] = dict1[key]

# Add or update keys from dict2
for key in dict2:
    if key in merged_dict:
        merged_dict[key] += dict2[key]  # Add the values
    else:
        merged_dict[key] = dict2[key]

print(merged_dict)

we can change in the dictionary key place we write value ,value place we 
write key that question asked
what is deepcopy and shell copy
what is args and kwargs
what is lambda function
what is lambda concern in aws
In AWS, when people mention a "Lambda concern", they are usually referring to important factors, limitations, or considerations to keep in mind when using AWS Lambda.
Cold Starts
Timeouts
Memory and CPU Limitations
Statelessness
Deployment Package Size
Execution Role (IAM Permissions)
Concurrency Limits
Logging and Monitoring

what is django restframework where its use

Where it is used:
DRF is widely used in various scenarios where a robust and scalable API is required, including:
Backend for Single-Page Applications (SPAs):
Providing data to JavaScript-based frontend frameworks like React, Angular, or Vue.js.
Mobile Application Backends:
Serving data to iOS and Android applications.
Integration with Third-Party Services:
Exposing data and functionality for integration with other applications or services.
Building Microservices:
Creating independent, self-contained API services that communicate with each other.
Data Distribution:
Providing a structured way to distribute data to various clients or systems.


python support multithreading or not
yes multithreading is supports
import threading

def print_numbers():
    for i in range(5):
        print(i)

t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_numbers)

t1.start()
t2.start()

t1.join()
t2.join()

what is django structure where we use urls 
In Django, the URLConf refers to the process of mapping URLs to views. This mapping is defined in a Python module, usually called urls.py. The configuration module specified in the ROOT_URLCONF setting in settings.py determines which module is used for URL mapping
this is therory questions
set vs dictionary
list comphersion vs generators
How to upload file in django
middleware
# django cycle
# what the difference postegresql and mysql
# what is microservice aritechacture
# what types of APIs is there two types soap Api xml and restapi response json 
# Decorators
# opps
# abstract class lo instance method pettacha anidi No pettalemu 
# path parameter anteandi vs query parameter anteandi
# paginetion antendi

# how its work get url lo ani vastayi ani put ,delete anteandi
# which logging we used how many types is there
2 project lo Extract data chesavu kada daniki a library use chesevu
How to implement oktaopen id authentication 
developer and tester same library use chestaru appudu ala virtual env use chestaru
If developers and testers use the same libraries in a Python project, they should use a shared environment configuration, but separate virtual environments. This ensures consistency without interfering with each other's work.

# Used by tester
python -m venv testenv
source testenv/bin/activate  # Windows: testenv\Scripts\activate
pip install -r requirements.txt
'''
'''what is git and github
in middleware we modify are not request and response
How django works
Mvc and Mvt
In django dinger tool template
How the works Apis'''
'''when api server is slow  I want 100 users from Delhi api/posts 
api server is slow that we will use scaling concept and after we will use load balancing 
Two types is there scaling Horizontal scaling it will helps the increasing server
another one vertical scaling its will increase RAM 
websockets vs restapi 
websockets is two way communication between client and server vs restapi is one way communication
cdn server delivery
In restapi stripe api are used are not 
how to check  palindorme  are not 
how to fetch second_highest number in the list
How to count the number vowels in string
How to check two string is anagram are not 
what is web scraping which automatic tools are we use
what is request module why are using in the request module we are using proxy or not
what is django structure
synorces tasks or ansynorces tasks are using
dictonary lo add cheyali ante ami function use chestavu anadu update anna
in django python where we used templates akkada rastavu anadu
create database then create table and fetch all the values and insert query rasanu
'''



'''
how to we deploy in lambda
A)When you create a function defined with a .zip file archive, you choose a code template, the language version, and the execution role for the function. You add your function code after Lambda creates the function.

To create the function
Open the Functions page of the Lambda console.

Choose Create function.

Choose Author from scratch or Use a blueprint to create your function.

Under Basic information, do the following:

For Function name, enter the function name. Function names are limited to 64 characters in length.

For Runtime, choose the language version to use for your function.

(Optional) For Architecture, choose the instruction set architecture to use for your function. The default architecture is x86_64. When you build the deployment package for your function, make sure that it is compatible with this instruction set architecture.

(Optional) Under Permissions, expand Change default execution role. You can create a new Execution role or use an existing role.

(Optional) Expand Advanced settings. You can choose a Code signing configuration for the function. You can also configure an (Amazon VPC) for the function to access.

Choose Create function.

How to deploy AWS Lambda?
A)
Step 1: Launch an Amazon EC2 instance.
Step 2: Configure your source content.
Step 3: Upload your application to Amazon S3.
Step 4: Deploy your application.
Step 5: Update and redeploy your application.
Step 6: Clean up.


------------------------------

This is coding questions
-----------------------------------------------------------------------------------
class A:
    def m(self):
        print("Hi")
class B(A):
    def m1(self):
        print("Hello")
obj = A()
obj = B()
obj.m()


a = [2,6,4,2,7,4,6,6,7]
from collections import Counter
print(Counter(a))

def find_highest_repeated_number(a):
    Counter = 1
    ans = 1
    for i in range(len(a)-1):
        if a[i]==a[i+1]:
            Counter += 1
        else:
            ans = max(Counter,ans)
            Counter = 1
    ans = max(ans,Counter)
    return ans
print(find_highest_repeated_number(a))    



'''code questions
input=str "Apple mango mango Gauva  Gauva mango"''''''
output = frequency apple is :1
mango = 3
Gauva = 2
Apple = 1
employees table lo nuchi city and department cloumns ravaliandu
fliter use chesa
employees table lo nuchi city job_titles ravali andu software enginner and 
principal enginner filter lo and operator ravali.'''
'''lambda function lo even numbers condition ravali one list isthey
nums = [1,2,3,4,5]
dict ni sort cheyali
create table name rasi primary value vundali anta'''


'''interivew questions for coding with out sort we will do on age key ascending order
list_data = [{'name':'abhi', 'age': 30},
        {'name': 'mayank', 'age': 25},
        {'name': 'Ravi', 'age': 27}]

sorted_list = sorted(list_data, key=lambda x: x['age'])
print(sorted_list)
    



def format_op(ip):
    """ one-liner code using in-built Counter function """
    return ''.join([str(val) + key for key, val in Counter(ip).items()])

print(format_op("aaaaabbbbbccccddd"))

def format_op(ip):
    """ without using in-built Counter function """
    # creating our own counter using for loop
    d = {} # {'a':5, 'b':5}
    for i in ip:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1

    return ''.join([str(val) + key for key, val in d.items()])

print(format_op("aaaaabbbbbccccddd"))

""" 
Question:2
Get the output from the given input in below format

ip = "aaaaabbbbbccccdddddddd"
op = 5 # highest number of times character repeated
"""
def find_highest_repeat_char(ip):
    counter = 1
    ans = 1
    for i in range(len(ip) - 1): 
        if ip[i] == ip[i+1]:
            # increment the counter since characters sitting beside are same
            counter += 1
        else:
            # store the max count and reset the counter
            ans = max(ans, counter)
            counter = 1
    
    # if last character in given ip is having highest repeated count
    ans = max(ans, counter)
    return ans
            
print(find_highest_repeat_char("aaaaabbbbbccccdddddddd"))

def lowest_repeat_char(ip):
    count = 1
    ans = 1
    for i in range(len(ip)-1):
        if ip[i]==ip[i+1]:
            count +=1
        else:
            ans = min(count,ans)
            count =1
    ans = min(count,ans)
    return count
print(lowest_repeat_char('aaaaaaaaccccccbbbddd'))
# how to find highest numbers in the list 
list = [1,2,3,1,2,3,1,2,1]

current_max_number = list[0]
for number in list:
    if number>current_max_number:
        current_max_number = number

print (current_max_number)

""" 
Question:3
reverse the string

ip = "suchi"
op = "ihcus"
"""

def reverse_str(ip):
    # using slicing 
    # return ip[::-1] 
    
    # using reversed() function
    # return "".join(reversed(ip))

    # using for-loop with negative index
    # for i in range(-1, -len(ip)-1, -1):
    #     print(ip[i], end='')

    # using list comprehension
    return ''.join([ip[i] for i in range(len(ip)-1, -1, -1)])

    # using factorial
    # if len(ip) == 0:
    #     return ip
    # else:
    #     return reverse_str(ip[1:]) + ip[0]

print(reverse_str("suchi"))

""" 
Question:4
using lambda function and retrieve first n even numbers
"""
n = 4
print(list(filter(lambda x:x%2==0, range(n*2))))

""" 
Question:4
Format given list into dict using index as keys and elements as values
"""

nums = [3,1,2,4]
l1=[76, 23, 45, 12, 54, 9] 
print("Original List:", l1)
 
# bubble sorting list using nested loops without used built in sort function
for i in range(0, len(l1)):
    for j in range(i+1, len(l1)):
        if l1[i] >= l1[j]:
            l1[i], l1[j] = l1[j],l1[i]
print("Sorted List", l1)

sa = [5,1,2,4,3]
print("original list:",sa)
for i in range(0,len(sa)):
    for j in range(i+1,len(sa)):
        if sa[i] >= sa[j]:
            sa[i],sa[j] = sa[j],sa[i]
print("sorted list",sa)
sa.sort()
print(sa)

my_dict = {"a": 3, "b": 1, "c": 2}

# Convert dictionary items to a list
items = list(my_dict.items())

# Selection Sort using a lambda function to access values
n = len(items) 
for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        if (lambda x: x[1])(items[j]) < (lambda x: x[1])(items[min_idx]):  
            min_idx = j
    items[i], items[min_idx] = items[min_idx], items[i]  # Swap elements

# Convert sorted list back to dictionary
sorted_dict = dict(items)
print(sorted_dict)
my_dict = {"a": 3, "b": 1, "c": 2}


# How can I sort dictionary values using a lambda function without using the sort function 
# Convert dictionary items to a list
items = list(my_dict.items())

# Selection Sort using a lambda function to access values
n = len(items)
for i in range(n):
    min_idx = i
    for j in range(i + 1, n):
        if (lambda x: x[1])(items[j]) < (lambda x: x[1])(items[min_idx]):  
            min_idx = j
    items[i], items[min_idx] = items[min_idx], items[i]  # Swap elements

# Convert sorted list back to dictionary
sorted_dict = dict(items)
print(sorted_dict)

#Here we using Bubble sort  How can I sort dictionary values using a lambda function without using the sort function
# Bubble Sort Using Lambda
my_dict = {"a": 3, "b": 1, "c": 2}

# Convert dictionary to a list of items (key-value pairs)
items = list(my_dict.items())

# Bubble Sort using lambda function
n = len(items)
for i in range(n):
    for j in range(n - i - 1):
        if (lambda x: x[1])(items[j]) > (lambda x: x[1])(items[j + 1]):  # Compare values
            items[j], items[j + 1] = items[j + 1], items[j]  # Swap

# Convert sorted list back to dictionary
sorted_dict = dict(items)
print(sorted_dict)

# How can we use a lambda function to sort the age in a dictionary?
data = [{'name': 'suchi', 'age': 24}, {'name': 'vinay', 'age': 12}, {'name': 'Bharathi', 'age': 32}]
sorted_data = sorted(data, key=lambda x: x['age'])
print(sorted_data)


ages = {'Alice': 25, 'Bob': 30, 'Charlie': 22}

# Sorting by age (values)
sorted_ages = dict(sorted(ages.items(), key=lambda item: item[1]))

print(sorted_ages)  # Output: {'Charlie': 22, 'Alice': 25, 'Bob': 30}

'''
when we use @classmethod and @staticmethod 

We generally use the class method to create factory methods. Factory methods 
return class objects ( similar to a constructor ) for different use cases.
We generally use static methods to create utility functions.
'''

class Person:
    @ classmethod
    def math(cls,marks):
        print('hi')

    @ staticmethod
    def subject(science,hindi):
        print(f"{science} is a 35/100 marks,{hindi} is a 45/100")

Person.math(45)  
Person.subject(35,45)        
# obj = Person()
# obj.math(45)
Person.math(45) 
# obj = subject()
# obj.subject(35,45)

class Method:
    def __init__(self,name):
        self.name = name
        print("This is constructor method")

obj = Method('dasd')  

class A:
    def __init__(self, name,age):
        self.name = name
        self.age = age

    def m(self):
        print("This is instance method")

obj = A('harika',21)
obj.m()

# class methods

class A:
    # This is constructor method
    def __init__(self, name):
        self.name = name
        print('Hi') 

class B(A):
    def m1(self):
        print('This is method overridding')
    
    # if you have same function then python execute last one
    def m1(self):
        print('This is a cat') 

obj = A('')  
obj = B('')
obj.m1()

class M:
    @ staticmethod
    def test(self):
        print("This is a static method")
        
    @ classmethod
    def test1(cls,name):
        print("This is a class method")

M.test('hi') 
obj = M()
obj. test('hi')
obj.test1('suchi')


"""Given a string s, reverse the order of characters in each word within a sentence while still preserving whitespace and initial word order.
Input: s = "Let's take LeetCode contest"
Output: "s'teL ekat edoCteeL tsetnoc"
"""

class Solution:
    def reverseWords(self, s: str) -> str:
        return ' '.join([i[::-1] for i in s.split()])

\
'''interview questions







246A) Garbage collection, an automatic memory management technique, is used by programming languages to deallocate memory that is no longer required by the program. 
253A) r+ mode opens the file if it exists, while w+ mode also opens the file, but it deletes all the content present in the file
252A) A subquery is a query that is nested inside a SELECT , INSERT , UPDATE , or DELETE statement, or inside another subquery.
255A) Break statement stops the entire process of the loop. Continue statement only stops the current iteration of the loop.
An abstract class in Python is typically created to declare a set of methods that must be created in any child class built on top of this abstract class.
When you use a PUT request, you are telling the server to completely replace the existing data with the new data you provide.

#PUT vs Patch
#PUT is a technique of altering resources when the client transmits data that revamps the whole resource.
#PATCH is a technique for transforming the resources when the client transmits partial data that will be updated without changing the whole data.


# paractice coding questions

a = [1,23,34,56]
for i in a:
    print(i)
    
for i in a: 
    if i%2==0:
        print(i)
value = int(input("Enter the number:"))
if value%2==0:
    print('even')
else:
    print('odd')


b = [1,2,2,3,4,5]
c = [1,23,34,56]

orginal_list = []
orginal_list1 = []
for i in b:
    if i not in orginal_list:
     orginal_list.append(i)
print(orginal_list)

remove_duplicate_values =list(set(b)) +list(set(c))
print(remove_duplicate_values)


a = True
b = True
print(a+b)
print(a is b)
print(a is not b)

c = input("Enter the value:")
d = input("Enter the value:")
print(c+d)

a = {'a':1,'b':3,'c':2,'d':4}
sorted_list = sorted(a.items(),key=lambda x:x[1])
sorted_dict = dict(sorted_list)
print(sorted_dict)

a = {'a':1,'b':'vinay'}
print(a.get('b',5))
a['b']='suchi'
print(a)
a.update({'c':40})
print(a)

a = {'a':1,'b':'vinay'}
b = {'c':40}

merged_dict = a|b
print(merged_dict)

a.update(b)
print(a)


# Lambda is a severless its AWS provided
# A) AWS Lambda is a serverless function service.


# Deep copy and shallow copy
# In Shallow copy, a copy of the original object is stored and only the reference address is finally copied. In Deep copy, the copy of the original object and the repetitive copies both are stored.
# what the difference normal function and generators
# Decorators How its perform
# In Django project basically two files is there asgi and wsgi what 
# the differences
# A) In Django, ASGI and WSGI are two different types of server interfaces used to handle requests. Here's a simple breakdown of the difference between WSGI and ASGI:
# WSGI (Web Server Gateway Interface)
# Works well for HTTP requests, but not suitable for WebSockets, long polling, or real-time features.
# ASGI (Asynchronous Server Gateway Interface)
# Supports both synchronous and asynchronous code.
# A live chat app, notification system, or anything needing WebSocket or async support.
# Middle ware use ante
# serializer ante anit
# what is python memory 
# what is grabage collections
# set vs dictionary
# How to use lambda in aws
# s3 bucket in aws
# what is polymoprism
# what is abstract user and Basic user means its inheritance we will extra add fields
# what is the meta class
# its work method overloading and overriddding in python

# coding questions
Name = 'sucharitha'
def reverse_words(Name):
    return ''.join([Name[i] for i in range(len(Name)-1,-1,-1)])
    
print(reverse_words('sucharitha'))

a = {5:876}
b = a
b['6']=78
print(a)

def my_decorator(func):
    def wrapper():
        print("Something before the function runs.")
        func()
        print("Something after the function runs.")
    return wrapper

@my_decorator  # Applying the decorator
def say_hello():
    print("Hello!")

say_hello()
# Book.objects.Filter(author_school_Name='') How many models is there and what relationship is there

# without using sort function
import heapq # to find second highest number in the list
list1 = [23,67,90,4,5]
second_highest = heapq.nlargest(2, set(list1))[1]
print("Second highest number is:", second_highest)



numbers = [10, 30, 20, 50, 40]
sorted_numbers = sorted(set(numbers))  # remove duplicates and sort
second_highest = sorted_numbers[-2]
print("Second highest number is:", second_highest)

# AWS Serverless Services List:
# Compute
# AWS Lambda – Run code without provisioning or managing servers.
# AWS Fargate – Run containers without managing EC2 instances (used with ECS or EKS).
# Storage & Databases
# Amazon S3 – Object storage service for any type of data.
# Amazon DynamoDB – Fully managed NoSQL database.
# Amazon Aurora Serverless – Serverless relational database for MySQL & PostgreSQL.
# Networking & API Management
# Amazon API Gateway – Manage APIs with scaling and security.
# AWS App Runner – Deploy and run containerized applications without managing servers.

# vs
# How to Check Your Server (EC2) List in AWS Cloud:
# Login to AWS Console: Go to AWS Management Console.
# Navigate to EC2 Dashboard:
# Search for EC2 in the AWS Console search bar.
# Click on EC2 to open the EC2 dashboard.
# View Running Instances:
# Click on Instances in the left sidebar.
# Here, you will see a list of all your running EC2 instances (servers).
# You can check details like Instance ID, Type, State (Running/Stopped), Public/Private IP, and more.
# Other AWS Server Lists You Might Be Looking For:
# ECS (Elastic Container Service): If using containers, check running container instances in ECS Dashboard.
# RDS (Relational Database Service): If using databases, check your managed database instances under RDS Dashboard.

#  Horizontal Scaling (Scaling Out/In)
# ✅ Definition: Adding or removing multiple instances (servers) to handle the workload.
# ✅ How It Works:

# Scaling Out: Adding more EC2 instances or containers to distribute the load.
# Scaling In: Removing instances when demand decreases.

#  Vertical Scaling (Scaling Up/Down)
# ✅ Definition: Increasing or decreasing the capacity (CPU, RAM, storage) of a single server.
# ✅ How It Works:

# Scaling Up: Upgrading an EC2 instance type (e.g., from t2.micro → t2.large).
# Scaling Down: Downgrading an instance when demand is low.

# Auto Scaling (AWS Auto Scaling)
# ✅ Definition: Automatically adjusts resources based on real-time demand using AWS Auto Scaling services.
# ✅ How It Works:

# Dynamic Scaling: Adds or removes instances based on CPU, memory, or network usage.
# Scheduled Scaling: Predefined scaling for expected traffic surges (e.g., during peak hours).
# ✅ Example in AWS:
# EC2 Auto Scaling Groups: Adjusts EC2 instance count based on demand.
# ECS & Fargate Auto Scaling: Scales containerized applications dynamically.

# which decorator we used in bulitin in your project
# Create a logging decorator to track API calls.
# Create an authentication decorator to verify API keys.
# Apply these decorators to API endpoints.

# When to Use ASGI vs WSGI?
# WSGI (Synchronous)	ASGI (Asynchronous)
# Performance	Slower with real-time apps	Faster for WebSockets, async DB

# WSGI (Web Server Gateway Interface)
#  How WSGI Works in Django?
# A user request (HTTP) is sent to the WSGI server (e.g., Gunicorn).
# The WSGI server passes the request to Django's WSGI application (wsgi.py).
# Django processes the request synchronously and returns a response.
# The WSGI server sends the response back to the user.

# ASGI (Asynchronous Server Gateway Interface)
# ✅ ASGI supports both synchronous & asynchronous requests.
# ✅ Works with WebSockets, long polling, and background tasks.
# ✅ Used with ASGI servers like Daphne, Uvicorn, and Hypercorn.

# 🔹 How ASGI Works in Django?
# A user request (HTTP/WebSocket) is sent to the ASGI server (e.g., Uvicorn, Daphne).
# The ASGI server routes the request to Django’s ASGI application (asgi.py).
# Django can handle async operations (e.g., WebSockets, async DB queries).
# The ASGI server sends the response back to the user.

# ASGI vs WSGI in Django: How They Work?
# Django supports both WSGI (Web Server Gateway Interface) and ASGI (Asynchronous Server Gateway Interface). These are protocols that define how web servers communicate with Django applications.

# How did you handle a critical scenario in your project?
# Handling critical scenarios in a project requires a structured approach, including identifying the issue, analyzing the root cause, implementing a solution, and monitoring the results. Below is an example of how I handled a critical scenario in a Django project.

list1 = [12,11,6,2,7]
# def find_nth_largest(list1, n=3): third highest number find cheyali anta
list1 = [12,11,6,2,7]
third_highest = sorted(list1, reverse=True)[2]  # Sort in descending order and get the third element
print("Third highest number:", third_highest)


def third_highest(numbers):
    if len(numbers) < 3:
        return "List must have at least three numbers"
    return sorted(numbers, reverse=True)[2]  # Sort in descending order and get the third element

# Example usage
numbers = [34, 67, 89, 65, 90]
print(third_highest(numbers))  # Output: 67
# list vs set
# How to you approach the programming this model
# what is the status code and what the internal error code in Django
# Status Codes in Django
# In Django, status codes are HTTP response codes that indicate the result of a request. These status codes follow the HTTP standard response codes (like 200 OK, 404 Not Found, 500 Internal Server Error, etc.).

# list ni sort cheyi built in function use chesi
# How to check the sentence is avaliable in the string or not 
# sentence = "India is big country"
# if "big" in sentence:
#     print("Yes, 'big' is present in the sentence.")
# else:
#     print("No, 'big' is not present.")
str1 = 'suchi'
str2 = 'ihcus'

def is_anagram(str1, str2):
    # Remove spaces and convert to lowercase (optional: for case-insensitive)
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    
    return sorted(str1) == sorted(str2)
print(is_anagram('suchi', 'ihcus'))

from collections import Counter

def are_anagrams(str1, str2):
    return Counter(str1) == Counter(str2)

# Example
print(are_anagrams("listen", "silent"))  # Output: True
print(are_anagrams("apple", "pale"))     # Output: False

def are_anagrams(str1, str2):
    return sorted(str1) == sorted(str2)

# Example
print(are_anagrams("listen", "silent"))  # Output: True
print(are_anagrams("hello", "world"))    # Output: False


def is_palindrome(s):
    return s == s[::-1]

# string ni reverse cheyi anadu built ni function use chesi without use chesi ani 
# How to fetch one value in set  and duplicate values vuntaya andadu
# string lo vunna values lo one senetence ni check cheyali andadu substring rasi frequency ga 
# models rayi andadu 
# Regular expressions in string 
# s = "hello world"
# print(s.upper())  # HELLO WORLD
# print(s.lower())  # hello world
# print(s.capitalize())  # Hello world
# print(s.title())  # Hello World
# print(s.swapcase())  # HELLO WORLD

# s = "hello world"
# print(s.startswith("hello"))  # True
# print(s.endswith("world"))  # True
# s = "hello world"
# print(s.find("world"))  # 6 (Index where "world" starts)
# print(s.replace("world", "Python"))  # hello Python
# s = "   Hello   "
# print(s.strip())  # "Hello" (Removes spaces from both sides)
# print(s.lstrip())  # "Hello   " (Removes from left)
# print(s.rstrip())  # "   Hello" (Removes from right)
# s = "Python123"
# print(s.isalpha())  # False (contains numbers)
# print(s.isdigit())  # False (not fully numeric)
# print(s.isalnum())  # True (letters + numbers)
# print("hello".islower())  # True
# print("HELLO".isupper())  # True
# print("Hello World".istitle())  # True
# How to fetch one value in set for ex: {1,23,45} we will use pop()
# my_set = {1,23,45}
# element = my_set.pop()
# print(element)
my_set = {1, 23, 45}
my_list = list(my_set)
print(my_list)

# Now you can use indexing
print(my_list[1])  # but note: order is not guaranteed!




people = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 20},
    {"name": "Charlie", "age": 30}
]
sorted_people = sorted(people, key=lambda x: x['age'])
'''



# Problem Statement: Two City Scheduling
# A company is planning to interview 2n candidates. Each candidate can be flown to either City A or City B.
# You are given an array costs where costs[i] = [aCosti, bCosti]:
# aCosti is the cost of flying the i-th person to City A.


# bCosti is the cost of flying the i-th person to City B.


# Objective
# Return the minimum total cost required to fly exactly n people to each city.



# Examples
# Example 1
# Input:
#  costs = [[10, 20], [30, 200], [400, 50], [30, 20]]
# Output:
#  110
# Explanation:
# Person 1 → City A → Cost = 10


# Person 2 → City A → Cost = 30


# Person 3 → City B → Cost = 50


# Person 4 → City B → Cost = 20


# Total Cost = 10 + 30 + 50 + 20 = 110

# Example 2
# Input:
#  costs = [[259, 770], [448, 54], [926, 667], [184, 139], [840, 118], [577, 469]]
# Output:
#  1859

# Example 3
# Input:
#  costs = [[515, 563], [451, 713], [537, 709], [343, 819], [855, 779], [457, 60], [650, 359], [631, 42]]
# Output:
#  3086


# Problem Statement: Two City Scheduling
# A company is planning to interview 2n candidates. Each candidate can be flown to either City A or City B.
# You are given an array costs where costs[i] = [aCosti, bCosti]:
# # aCosti is the cost of flying the i-th person to City A.


# bCosti is the cost of flying the i-th person to City B.


# Objective
# Return the minimum total cost required to fly exactly n people to each city.



# Examples
# Example 1
# Input:
#  costs = [[10, 20], [30, 200], [400, 50], [30, 20]]

#  costs = [[10, 20], [30, 200], [400, 50], [30, 20]]
# sums = []

# for cost in costs:
#     s = cost[0] + cost[-1]
#     sums.append(s)

# print("Sums:", sums)
# Output:
#  110
# Explanation:
# Person 1 → City A → Cost = 10


# Person 2 → City A → Cost = 30


# Person 3 → City B → Cost = 50


# Person 4 → City B → Cost = 20


# Total Cost = 10 + 30 + 50 + 20 = 110

# Example 2
# Input:
#  costs = [[259, 770], [448, 54], [926, 667], [184, 139], [840, 118], [577, 469]]
#  from itertools import combinations

# costs = [[259, 770], [448, 54], [926, 667], [184, 139], [840, 118], [577, 469]]
# sums = [x[0] + x[1] for x in costs]
# target = 1859
# found = False

# for r in range(1, len(sums)+1):
#     for combo in combinations(sums, r):
#         if sum(combo) == target:
#             print("Combination that sums to 1859:", combo)
#             found = True
# if not found:
#     print("No combination sums to 1859.")
# Output:
#  1859

# Example 3
# Input:
# costs = [[515, 563], [451, 713], [537, 709], [343, 819], [855, 779], [457, 60], [650, 359], [631, 42]]
# Output:
#  3086

#  input = [1,[2,3], 4[5,6]] #
# output = [1,2,3,4,5,6]


# char = iaaaiiiai # duplicate i should replace with any special character
# output = iaaa$$$a$


# char = replace_duplicates(char,'i','$')
# print(char)


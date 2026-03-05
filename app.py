import requests, json

URL = "http://127.0.0.1:8000/udata/"

#CRUD Operations

def get_data(id=None):
    data = {}
    if id is not None:
        data = {'id':id}
    
    r = requests.get(url = URL,params=data)
    data = r.json()
    print(data)

# get_data()

def post_data():
    data = {'name':'akhand','phno':9876877500,'city':'CHennai'}
    json_data = json.dumps(data)
    r = requests.post(url = URL, data = json_data)
    data = r.json()
    print(data)

post_data()

def update_data():
    data = {'id':14,'name':'Raj','city':'Lahore'}
    json_data = json.dumps(data)
    r = requests.patch(url = URL, data = json_data)
    data = r.json()
    print(data)

# update_data()


def delete_data(id):
    data = {'id':id}
    json_data = json.dumps(data)

    r = requests.delete(url = URL, data = json_data)
    data = r.json()
    print(data)

# print('1. Show Details')
# print('2. Create a New User')
# print('3. Update Existing User')
# print('4. Delete Any User')
# choice = int(input("Enter your choice: "))

# if choice == 1:
#     id = int(input("Enter Id of User: "))
#     get_data(id)

# elif choice == 2:
#     name = input("Enter Name of User: ")
#     phno = int(input("Enter Phno of User: "))
#     city = input("Enter City of User: ")
#     post_data(name,phno,city)

# elif choice == 3:
#     id = int(input("Enter Id of User: "))
#     name = input("Enter Name of User: ") 
#     phno = int(input("Enter Phno of User: "))
#     city = input("Enter City of User: ")
#     update_data(id,name,phno,city)

# elif choice == 4:
#     id = int(input("Enter Id of User: "))
#     delete_data(id)

# else:
#     print("Entered wrong Input")
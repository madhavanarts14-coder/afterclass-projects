print("====student app permissions manager====")

camera = 1       
mic = 2   
storage = 4   

#App lists
approved_apps = ["coding app", "math app", "reading app", "science app"]
restricted_apps = ["gaming app", "shopping app", "social media app"]

# ask for the requested app
requested_app = input("Which app do you want to use: ").strip().lower()

print("\n======Identity Operator Check =======")
#check the data type of age
age = 12  
if type(age) is type(int):
    print("the age is stored as a number")
if type(age) is not type(int):
    print("the age is not stored as a text")

#check if the app is approved or not
print("\n====Membership Operator Check====")
if requested_app in approved_apps:
    print("app is an approved student app")
else:
    print("app is not a approved student app")

if requested_app not in restricted_apps:
    print("This app is not restricted")
else:
    print("access denied : app is restricted")


print("\n====App Permission Settings====")
#checks the permissions from binary values of camera, storage and microphone values
student_permissions = 0 
student_permissions = camera | mic 

print("Permission bits: ", bin(student_permissions))  

if student_permissions & camera != 0:
    print("Camera enabled")

if student_permissions & mic != 0:
    print("Microphone enabled")

if student_permissions & storage != 0:
    print("storage enabled")
else:
    print("storage disabled")


print("\n====Bit Shift Demonstration====")
#shows left shift and right shift used on the camera, microphine and storage values
print("Camera bit:", bin(camera))
print("after left shift : ", bin(camera << 1))

print("Storage bit:", bin(storage))
print("after right shift : ", bin(storage >> 1))

print("\n====Final Access Result====")

#prints final result if the app is approved or not
if requested_app in approved_apps and requested_app not in restricted_apps:
    print("access granted to ", requested_app)
else:
    print("access denied to ", requested_app)


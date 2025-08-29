data= []
file=open("data.txt", "r")
for i in file:
    info = i.strip().split(",")  
    data.append(info)  


def vaild_email(email):

    if not email.endswith("@gmail.com"):
       return False 
    name= email[:-10]
    if not name:
        return False
    if name != name.lower():
        return False
    if name.startswith(".") or name.endswith("."):
        return False
    if ".." in name:
        return False
    for char in name:
        if  not (char.isalnum() or char == "."):
         return False
    if not any (char.isdigit() for char in name):
     return False
    return True

def valid_phone_number(number):
    number = str(number)
    if number.startswith("+91"):
        number = number[3:]
    elif number.startswith("91"):
        number = number[2:]
    
    if len(number) != 10 or not number.isdigit():
        return False
    if number[0] not in "6789":
        return False
    return True

  
def vaild_aadhaar(number):
    number=str(number)

    if len(number) != 14:
     return False
    for i in range(len(number)):
        if i in [4,9]: 
            if number[i] != " ":
                return False
        else:  
            if not number[i].isdigit():
                return False
    if number[0] in ['0', '1']:
        return False        
    return True
number="5878 9087 3245"

    
def mask_email(email):
   id,rest= email.split("@")
   name=id[:2]
   for i in id[2:]:
      name +="*"
   return name + "@" + rest


def mask_phone(number):
    phone = ""
    for i in range(len(number) - 4):   
     phone += "*"                
    return phone + number[-4:]               

def mask_aadhaar(number):
    aadhaar = ""
    for i in range(len(number) - 4):  
        if number[i] == " ":           
            aadhaar += " "
        else:
            aadhaar += "*"
                 
    return aadhaar +number[-4:] 



file=open("masked_data.txt","w")
for i in data:
     masked_email = mask_email(i[2])       
     masked_phone = mask_phone(i[3])
     masked_aadhaar = mask_aadhaar(i[4]) 

     file.write(f"name: {i[0]}" + "\n")
     file.write(f"age : {i[1]}" + "\n")
     file.write(f"email: {masked_email}" + "\n")
     file.write(f"phone: {masked_phone}" + "\n")
     file.write(f"aadhaar: {masked_aadhaar}" + "\n")




   
print("hello, world!")
print("your learning path\n\t - Python\n\t - Data Science\n\t - Machine Learning")

name = "nisha"
age = 25
height = 5.6
isstudent = True
work = None

print("name is ", name)
print("age is "+ age)
print(f"Name: {name}, Age: {age}, Height: {height}, Is Student: {isstudent}, Work: {work}") 
print(type(name));
print(type(age));
print(type(height));
print(type(isstudent));
print(type(work));

phone = "+49 (176) 123-45678"
print(phone.replace("+","00").replace(" ","").replace("(","").replace(")","").replace("-",""))


text = "968-Maria, ( Data Engineer ) ;; 26y  "
desiredstring = "name: Maria, Role: Data Engineer, age: 26"

cleanded_text = text.strip().replace(";;", ",").replace("-", ":").replace("(", "").replace(")", "").replace("y", "").strip()
print(cleanded_text)

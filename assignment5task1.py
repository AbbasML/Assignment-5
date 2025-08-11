dict={'Alice':85,'Abbas':98,'Raj':78,'Rahul':56}
name=input("Enter the name of the student:")

if name in dict:
    print("{}'s marks {}: ".format ( name,dict[name]))
else:
    print("Student '{}' not found in the records".format (name))
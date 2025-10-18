#Dictionary
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1946
}
print(thisdict)
#Dictionary length
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(len(thisdict))
#Dictionary access items
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict["model"])
#Dictionary access items
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict.get("year")
print(x)
#Get keys in dictionary
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict.keys()
print(x)
#We can add elements into dictionary
car = {
  "brand": "Toyat",
  "model": "Camery",
  "year": 1978
}
x = car.keys()
print(x)
car["color"] = "white"
print(x)
#Change values in dictionary
car = {
  "brand": "Toyat",
  "model": "Camery",
  "year": 1978
}
thisdict["year"] = 2018
print(thisdict)
#Update dictionary
car = {
  "brand": "Toyat",
  "model": "Camery",
  "year": 1978
}
car.update({"year": 2020})
print(car)
#Adding the items
car = {
  "brand": "Toyat",
  "model": "Camery",
  "year": 1978
}
car["color"] = "red"
print(car)
#Remove the items
thisdict = {
  "brand": "Toyota",
  "model": "Camery",
  "year": 1978
}
thisdict.pop("model")
print(thisdict)
#Remove the last item
thisdict = {
  "brand": "Toyota",
  "model": "Camery",
  "year": 1978
}
thisdict.popitem()
print(thisdict)
#Clear the items
thisdict = {
  "brand": "Toyota",
  "model": "Camery",
  "year": 1978
}
thisdict.clear()
print(thisdict)
#Loop dictionary to show all key
thisdict = {
  "brand": "Toyota",
  "model": "Camery",
  "year": 1978
}
for x in thisdict:
  print(x)
#Loop dictionary to show all values
thisdict = {
  "brand": "Toyota",
  "model": "Camery",
  "year": 1978
}
for x in thisdict:
  print(thisdict[x])
#You can also use the values() keyword
thisdict = {
  "brand": "Toyota",
  "model": "Camery",
  "year": 1978
}
for x in thisdict.values():
  print(x)
#You can also use the keys() keyword
thisdict = {
  "brand": "Toyota",
  "model": "Camery",
  "year": 1978
}
for x in thisdict.keys():
  print(x)
#Returns all values and keys to use items
thisdict = {
  "brand": "Toyota",
  "model": "Camery",
  "year": 1978
}
for x,y in thisdict.items():
  print(x,y)
#Copy the dictionary
thisdict = {
  "brand": "Honda",
  "model": "Civic",
  "year": 1970
}
mydict = thisdict.copy()
print(mydict)
#Copy the dictionary to another dict() keyword
thisdict = {
  "brand": "Honda",
  "model": "Civic",
  "year": 1970
}
mydict = dict(thisdict)
print(mydict)
#Nested dictionary
myfamily = {
  "child1" : {
    "name" : "Sheri",
    "Year" : 2001
  },
  "child2" : {
    "name" : "Ali Raza",
    "Year" : 1998
  },
  "child3" : {
    "name" : "Naeem",
    "year" : 1992
  }
}
print(myfamily)
#Acces items in nested dictionary 
myfamily = {
  "child1" : {
    "name" : "Sheri",
    "Year" : 2001
  },
  "child2" : {
    "name" : "Ali Raza",
    "Year" : 1998
  },
  "child3" : {
    "name" : "Naeem",
    "year" : 1992
  }
}
print(myfamily["child2"]["name"])
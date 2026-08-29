states_of_america = ["Delaware", "Pennsylvania", "New Jersey", "Georgia", "Connecticut", "Massachusetts", "Maryland", "South Carolina", "New Hampshire", "Virginia", "New York", "North Carolina", "Rhode Island", "Vermont", "Kentucky", "Tennessee", "Ohio", "Louisiana", "Indiana", "Mississippi", "Illinois", "Alabama", "Maine", "Missouri", "Arkansas", "Michigan", "Florida", "Texas", "Iowa", "Wisconsin", "California", "Minnesota", "Oregon", "Kansas", "West Virginia", "Nevada", "Nebraska", "Colorado", "North Dakota", "South Dakota", "Montana", "Washington", "Idaho", "Wyoming", "Utah", "Oklahoma", "New Mexico", "Arizona", "Alaska", "Hawaii"]
print(states_of_america[-1])
states_of_america[2] ="New york"
print(states_of_america[2])
states_of_america.insert(0, "New Jersey")
print(states_of_america[0])
states_of_america.append("abcd")
lst = states_of_america
print(lst)
print(lst.count("abcd"))

#List methods:
lst.extend([1, 2, 3, 4])
print(lst)
lst.remove("abcd")
print(lst)
lst.append([1, 2,3, 4 ])
print(lst)
lst1 = lst.copy()
print(lst1)
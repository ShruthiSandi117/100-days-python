my_dictionary = { "numbers": [1, 2, 3, 4, 5], "dic": {'a':"apple", 'b':"Ball", 'c':"cat"}, 45: "number" }
print(my_dictionary["numbers"][2])
print(my_dictionary["dic"]['b'])
print(my_dictionary[45])

travel_log = {
  "France": {
    "cities_visited": ["Paris", "Lille", "Dijon"],
    "total_visits": 12
   },
  "Germany": {
    "cities_visited": ["Berlin", "Hamburg", "Stuttgart"],
    "total_visits": 5
   },
}
print(travel_log["Germany"]["cities_visited"][2])
#iterate 0 to 10 using for loop, do the same using while loop.
# i=0
# while i<=10:
#     print(i)
#     i=i+1
#Iterate 10 to 0 using for loop, do the same using while loop.
# i=10
# while i >=0:
#     print(i)
#     i=i-1
#Write a loop that makes seven calls to print(), so we get on the output the following triangle:

  #
  ##
  ###
  ####
  #####
  ######
  #######
# rows = 7
# for i in range(1,rows+1):
#     for j in range(i):
#         print("#",end='')
#     print("")
    

    #Use nested loops to create the following:

# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #
# # # # # # # #

# rows = 8
# for  i in range(1,rows+1):
#     for j in range(rows+1):
#         print("#",end="")
#     print("")

#Print the following pattern:

# 0 x 0 = 0
# 1 x 1 = 1
# 2 x 2 = 4
# 3 x 3 = 9
# 4 x 4 = 16
# 5 x 5 = 25
# 6 x 6 = 36
# 7 x 7 = 49
# 8 x 8 = 64
# 9 x 9 = 81
# 10 x 10 = 100
# 
import json

# 1. Load the file directly from the data folder
with open("data/country_data.py", "r", encoding="utf-8") as file:
    countries = json.load(file)

# 2. Total number of unique languages
unique_languages = set()
for country in countries:
    for language in country["languages"]:
        unique_languages.add(language)

print(f"Total unique languages: {len(unique_languages)}")

# 3. Ten most spoken languages (by number of countries)
language_counts = {}
for country in countries:
    for language in country["languages"]:
        language_counts[language] = language_counts.get(language, 0) + 1

sorted_languages = sorted(language_counts.items(), key=lambda x: x[1], reverse=True)

print("\nTop 10 most spoken languages:")
for language, count in sorted_languages[:10]:
    print(f"{language}: {count} countries")

# 4. Ten most populated countries
sorted_countries = sorted(countries, key=lambda x: x["population"], reverse=True)

print("\nTop 10 most populated countries:")
for country in sorted_countries[:10]:
    print(f"{country['name']}: {country['population']:,}")

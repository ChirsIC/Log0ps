# a= 18
# #b = int(input("Enter a number: "))
# b= 16
#
# # ==, !=, >, <, >=, <=
# # takes thing and returns True or False
# print(a > b)
# #Not Operator [Not] : Reverses tha boolean value. So true becomes false/ and False becomes True
#
# is_raining = bool(input("Is it raining?: Leave Blank for False. Type anything for True: "))
#
# is_not_raining = not is_raining
#
# print(f"Is it not raining?: {is_not_raining}")
#
# '''
# Operator False table
#         a       b       a & b
#         T       T       T
#         T       F       F
#         F       T       F
#         F       F       F
# Only True if both are True
# '''
# is_raining = True
# is_sunny = True
#
# is_rainbow = is_raining and is_sunny
# print(f"There is a rainbow: {is_rainbow}")
#
# has_good_grades = True
# over_18 = True
# discount = over_18 or has_good_grades
# print(f"There is a discount: {discount}")
#
# '''
# Operator False table
#         a       b       a & b
#         T       T       T
#         T       F       T
#         F       T       T
#         F       F       F
# Only True if one is True
# '''
# #---------------------------------------------------
# '''
# [Not] Truth Table
#         a       not a
#         T       F
#         F       T
# '''
'''
print()
print("CHALLENGE 2: WEATHER ADVISOR")
print("-" * 40)
print("Create a program that gives clothing advice based on weather conditions.")
print("Rules:")
print("  If temperature > 75 AND not raining: 'Wear shorts and a t-shirt!'")
print("  If temperature <= 32 OR snowing: 'Wear a heavy coat and boots!'")
print("  Otherwise: 'Dress comfortably!'")
print()
'''


# TODO: Create a variable called 'temperature' and assign it a number (try 80 first)
temperature = int(input("Enter temperature: "))
# TODO: Create a variable called 'is_raining' and assign it True or False
is_raining = False
# TODO: Create a variable called 'is_snowing' and assign it True or False
is_snowing = False
# TODO: Write an if statement using 'and' and 'not': if temperature > 75 and not is_raining
# TODO: Inside the if, print "Wear shorts and a t-shirt!"
# TODO: Add an else statement
# TODO: Inside the else, write another if using 'or': if temperature <= 32 or is_snowing
# TODO: Inside that if, print "Wear a heavy coat and boots!"
if temperature > 75 and not is_raining:
    print("Wear shorts and a t-shirt!")
else:
    if temperature <= 32 or is_snowing:
        print("wear a heavy coat and boots!")
    else:
        print("Dress comfortably!")


# TODO: Add a final else that prints "Dress comfortably!"
# TODO: Test with different values:
#       Try: temp=80, raining=False, snowing=False
#       Try: temp=25, raining=False, snowing=True
#       Try: temp=60, raining=True, snowing=False
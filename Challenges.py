# a = 10
# b = 2
#
# a *= b
#
# print(a)
#
# def is_acceptable_password(password: str) -> bool:
#     if (is_acceptable_password) < 6:
#         return False
#
#
# print("Example:")
# print(is_acceptable_password("short"))
#
# # These "asserts" are used for self-checking
# assert is_acceptable_password("short") == False
# assert is_acceptable_password("muchlonger") == True
# assert is_acceptable_password("ashort") == False
#
# print("The mission is done! Click 'Check Solution' to earn rewards!")


n = int(input())

for number in range(1,11):
    if number == 5:
        continue
    print(number)
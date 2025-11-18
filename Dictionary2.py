#Count the occurance of vowels in the string entered by the user
# i=input("Choose a string value")
# print(i)
# vowels={"a":0,
#         "e":0,
#         "i":0,
#         "o":0,
#         "u":0,
# }
# for i in i:
#     if i in vowels:
#         vowels[i]+=1
# print(vowels)

# #Approach 2
# j=input("Choose a string value")
# vowel_list=[]
# vowels2=[]
# for i in j:
#     if i in vowel_list:
#         if i in vowels2:
#             vowels2[i]+=1
#         else:
#             vowels2[1]=1
# print(vowels2)

#Finding if number entered by the user is a panagram or not
num_as_string=input("Enter a number")
num_count={
    "1":0,
    "2":0,
    "3":0,
    "4":0,
    "5":0,
    "6":0,
    "7":0,
    "8":0,
    "9":0,
    "10":0,
}

for i in num_as_string:
    if i in num_count:
        num_count[i]+=1
panagram=True
for c in num_count.values():
    if c==0:
        panagram=False
if panagram:
    print("Entered number is a panagram")
else:
    print("Entered number is not a panagram")




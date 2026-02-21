# for i in range(0, 11):
#     print("liczba: " , i)



# for  i in range (50, 101):
#     print(i)


# for i in range(1, 21):
#     if ( (i % 2) == 0 ) :
#         print ( str(i) + ' jest przysta')


# sum = 0
# for yh in range (1, 101):
#     sum += yh
#     print (sum)
# print ('Suma liczb od 1 do 100 to: ' + str(sum))

# for i in range (1,11):
#     kwadrat = i ** 2
#     print (f'kradrat {i} to {kwadrat}')


x = 20
y = 2000000000000

line = ''
for i in range (0,x):
    line += "*"

for j in range(0, y):
    print(line)


# for i in range (1, 21):
#     for j in range (1, 91):
#         print ( '{: >6d}'.format(i * j) , end='')
#     print ()
num = 1
count = 0

while num <= 200:
    if num%5==0 and num%10==0:
        count = count + 1
    num = num + 1
print(count)
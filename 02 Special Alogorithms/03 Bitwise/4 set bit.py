# Find the number of bit for any intreger n 
# set bit = if the bit is 1

#  example :
# 5 ->> 0101 set bit = 2 (0 th and 3 rd)
def count_set_bit(n):
    count =0
    while(n):
        n = n & n-1
        count+=1
    return count


print(count_set_bit(22))


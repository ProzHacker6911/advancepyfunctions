n1 = [9815472,971235691247]
n2 = ["abcdefg90","abcdefg91"]
n3 = zip(n1,n2)
print(list(n3))
x1 = [1,2,3,4]
y2 = [4,3,2,1]
for x,y  in zip(x1,y2[::-1]):
    print(x,y)
n1 = [0,1,2,3,4,5,6,7,8,9]
n2 = [9,8,7,6,5,4,3,2,1,0]
result = map(lambda x,y:x+y,n1,n2)
print("Addition of two list: ",list(result))
n3 = [1234,5678]
def square(n):
    return n*n
xyz = map(square,n3)
print(list(xyz))
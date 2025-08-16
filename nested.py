
print("half pyramid pattern of stars (*):")
n=int(input("enter the number of ros: "))
for i in range (n):
    for j in range(i+1):
        print("*",end="")
    print()
    
n=5
for i in range (n,0,-1):
    for j in range (i):
        print("*",end=" ")
    print()

n=5
for i in range (1,n+1):
    for j in range (1,i+1):
        print(j,end=" ")
    print()

#floyed triangle
n=8
num=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(num,end=" ")
        num=num+1
    print()

m=5
for i in range(1,m+1):
     for j in range(1,i+1):
         if j==1 or j==i or j==m:
             print("*" ,end=" ")
         else:
          print(" ",end=" ")
     print()

row=5
for i in range(1,row+1):
        for j in range(row-i):
            print(" ",end=" ")
        for j in range(1,2*i):
              print(j,end=" ")
        print()


     



   

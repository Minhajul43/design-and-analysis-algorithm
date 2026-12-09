#Linear Search
import re


n=int(input())
arr=list(map(int,input().split()))
x=int(input())

result=-1
for i in range(n):
  if arr[i]==x:
    result=i
    break
  else:
    print("Not found")
print(result)
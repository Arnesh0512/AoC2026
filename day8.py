input="""Seed: cdnbhrvq
Password start: 1290
Password length: 16"""

input = input.split("\n")
seed = input[0].split(" ")[1]
start = int(input[1].split(" ")[2])
length = int(input[2].split(" ")[2])
password = seed

i=1
while(len(password) < (start+length)):
   password+=password[i-1:(2*i)-1][::-1]
   i+=1
print(password[start-1:start+length-1])    
 
 
"""k1 =  100000000000000
n1 = int(((((8*(k1+start+length-len(seed)))+1)**0.5)-1)/2)
m1 = n1+1
print(n1,m1)

k2 = m1
n2 = int(((((8*(k2+k2-len(seed)))+1)**0.5)-1)/2)
m2 = n2+1
print(n2,m2)


password = seed
i=1
while(i<=m2):
   password+=password[i-1:(2*i)-1][::-1]
   i+=1
   
password = password[m1-1:(2*m1)-1][::-1]
start = k1+start-((n1*(n1+1))//2)-len(seed)
print(password[start-1:start+length-1])  """


#cqvvnbhdncqhrvnb



k = 10**14
for i in range(length):
    index = k+start-1+i
    while(index>(len(seed)-1)):
        n1 = int(((((8*(index-len(seed)))+1)**0.5)-1)/2)
        m1 = n1+1
        index = index-(((n1*(n1+1))//2)+len(seed))
        index = (m1-1)-index
        index = (m1-1)+index
    print(seed[index],end="")


    
import pwn
from pwn import*
p=process("/challenge/babyrev-level-21-1")

def syscall(a,b,c):
	return a.to_bytes(1,"little")+b.to_bytes(1,"little")+c.to_bytes(1,"little")

s=b''
l=['/','f','l','a','g','\0']
for i in range(0,len(l)):
	s+=syscall(4,2,ord(l[i]))
	s+=syscall(64,0,2)

#Checking content of stack
s+=syscall(4,2,1)
s+=syscall(4,8,1)
s+=syscall(4,64,5)
s+=syscall(32,2,32)

#Opening file
s+=syscall(4,2,1)
s+=syscall(4,8,0)
s+=syscall(32,8,2)

#Reading into memory
s+=syscall(4,8,30)
s+=syscall(4,64,60)
s+=syscall(32,4,64)

#Writing the flag to stdout
s+=syscall(4,2,1)
s+=syscall(4,8,30)
s+=syscall(32,2,32)

#exit syscall
s+=syscall(32,16,32)
p.send(s)
p.interactive()

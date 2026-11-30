# intiger type
# x=101
# y=177753790276355537779200020775536627771777726367817181
# print(x)
# print(y)
# print(type(x))
# print(type(y))
#
#Float type
# f=1.345689034568902345678
# print(f)
# print(type(f))
#
# f1=6.89
# print(f1)
# print(type(f1))
from enum import nonmember


# d=1.2e5
# print(d)

#complex data type
# z=3+4j
# print(z)
# print(type(z))
# print(z.real)
# print(z.imag)

# x=10+1.5j
# print(x)
# print(type(x))
# print(x.real)
# print(x.imag)

# Y=0b111+8j
# print(Y)
# print(type(Y))
# print(Y.real)
# print(Y.imag)

# a=0b1100100
# print(a)
#
# b=100
# print(oct(100))
# print(hex(100))
# print(bin(100))

#boolean data type
# a=10
# b=20
# print(a==b)
# print(a<b)
#
# print(True+True)
# print(False-True)
# print(False*True)
# print(False/True)
# print(False//True)
# print(False%True)
# print(False**True)

#string datatype
# s1="QAcircle"
# s2="qacircle"
# s3="QACIRCLE"
# s4="QACircle"
# print(s1==s2)
# print(s1)
# print(s2)
# print(s1 is s2)
# print(s1>s3)
# print(s1>s4)
#
# #muktiline string literal
# x="""Hi, welcome to QAcircle
# Good morning
#   we are learing python"""
# print(type(x))

# y=" This is 'my number"
# y1='" This is my character"'
# print(y)
# print(y1)
# z="good morning!!!, welcome to 'the python' class"
# print(z)

# x="""Good morning my self "vani" from bangalore
# i also good communication knowledge
# and team worker"""
# print(x)

#slicing of stings
# S="QAcirce"
# print(S)
# print(type(S))
# print(id(S))
# print(len(S))
# print(S[-1])
# print(S[::-1])
# print(S[3:])
# # print(S[7])
# print(S[4])
# print(S[-7])
# print(S[:])
# print(S[3:])
# print(S[1:4])
# print(S[3:8])
# print(S[-3:])
# print(S[-4:-2])

#bytes datatypes
# X=[10,20,30,40,50,60]
# b=bytes(X)
# print(b)
# print(type(b))
# print(b[-1])
# b[2]=30

# x1=[10,20,30,40,50,60,255,6]
# b1=bytes(x1)
# print(b1)
# print(b1[-1])

# x=[10,20,30,40,50,60]
# b=bytearray(x)
# print(b)
# print(type(b))
# b(2)=70
# print(b)

# LIST datatype
# l=[10,20,40,50,60,"BG","pavan","QAcircle",10.9,100.9,10,10]
# print(l)
# print(type(l))
# print(len(l))
# print(l[-6])
# l.append(1000)
# print(l)
# l.remove(10)
# print(l)
# l.remove(10)
# print(l)
# l[-1]=222
# print(l)

# TUPLE DATA type
# t=(10,20,40,50,60,"BG","pavan","QAcircle",10.9,100.9,10,10)
# print(t)
# print(type(t))
# print(t[4])
# # t[4]=600
# # print(t)

#RANGE data type
# for i in range (10):
#     print(i)

# for i in range (10,20):
#     print(i)

# for i in range(2,20,2):
#     print(i)
#     #print(i)

#set data type
# s={10,20,40,50,60,"BG","pavan","QAcircle",10.9,100.9,10,10}
# print(s)
# s.add(47)
# print(s)
# s.remove(47)
# print(s)
# for i in s:
#     print(i, end="  ")

#frozen set data type
# s={10,20,40,50,60,"BG","pavan","QAcircle",10.9,100.9,10,10}
# print(s)
# fs=frozenset(s)
# print(fs)
# print(type(fs))
# #fs.add(102)
# for i in s:
#     print(i, end="  ")


#Dictionary data type
# d={101:"qacircle",102:"pavan",103:23,104:199.9,101:"vani"}
# print(d)
# print(type(d))
# d1={}
# print(d1)
# d1['a']="my self"
# print(d1)
# d1['b']=("vani")
# d1['c']="shree"
# print(d1)
# d1.clear()
# print(d1)

#None data type
# def hello():
#    a=100
#    print(hello())
#
#    b=None
#    print(b)
#    print(type(b))


#type casting/type conversion
# int_num1=200
# float_num2=400.234
# print(int_num1)
# print(type(int_num1))
# print(float_num2)
# print(type(float_num2))
#
# #int conversion
# x=int_num1+float_num2
# print(x)
# print(int_num1+float_num2)
# print(int(int_num1+float_num2))
# print(int(True))
# print(int(False))
# print(int("93"))
# print(int(29.9))
# print(int("vani"))
# print(int(10+4j))

#flaot conversion
int_num1 = 200
float_num2 = 400.234
x=int_num1+float_num2
print(x)
print(int_num1+float_num2)
print(float(int_num1+float_num2))
print(float(True))
print(float(False))
print(float("93.8"))
print(float(29.9))
#print(float("vani"))
print(float(10+4j))
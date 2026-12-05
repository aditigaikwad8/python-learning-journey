# String & Numeric Values can operate together with *

A ,B = 2,3
Txt ="@"
# multiply string with that many times as number @@@@@@

print(2 * Txt * 3)


# String & String can operate with '+' --->Called as Concatenation
C,D = "2",3
Txt = "@"
print((C +Txt)*D)

# Numeric Values can operate with all arithmetic operators
E,F=2,3
G=4
print(E+F * G) # 2+3*4 = 14 ---According to operator precedence

# Arithmetic expression with Integer & Float values will result in Float value
H,I=10,5.0
J = H*I
print(J) # 50.0 not 50 because one of the value is float

# Result of Division operator with two integers will result in float value
K,L=1,2
M = K/L
print(M) # 0.5 not 0 because division operator always results in float value

#Integer division with float and int will give int displayed as float
N,O=1.5,3
P = N//O
print(P,N/O) # 0.0 not 0 because one of the value is float

# Floor gives closest integer value less than or equal to the float value
# Result of (A//B )is same as floor(A/B)

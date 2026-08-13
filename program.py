#data type
x = 42
print(type(x))
print(isinstance(x , int ))  #true

#numerical type
#int
p = 125
print(p + 25)
print(p // 10)
print(p % 10)
print(2 ** 8)

#float
M = 12.75
print(round(M , 1))
print(abs(-3.5))

#complex
z = 3 +4j
print(z.real)
print(z.imag)
print(z.conjugate())

#operations
a , b = 17 , 5
print(a/b)
print(a//b)
print(a%b)
print(divmod(a,b))

#Conversion
print(int(12.9))
print(float("3.14"))
print(complex(2,5))

#boolean type
is_auth = True
failed_attempt = 4

print(failed_attempt > 3)
print(is_auth and failed_attempt < 5)
print(not is_auth)

#Truth table conversion
print(bool(a))
print(bool(""))
print(bool([]))
print(bool("admin"))

#string type
print(prot[0])
print(prot[-1])
print(prot[1:4])
print(prot * "traffic")
print("i" in prot)
print(prot.upper())
log = " ALERT: Suspicious VPN traffic"
print(log.strip())
print(log.lower())
print(log.replace("VPN" , "PROXY"))
print(log.split())
print("-".join(["tcp" , "443"]))
print(log.count("s"))
print(log.find("VPN"))
print(log.startswith(" ALERT"))
ip = "192.168.1.18"
octets = ip.split(".")
print(octets)
user, role = ("Rohit:Admin".split(":"))

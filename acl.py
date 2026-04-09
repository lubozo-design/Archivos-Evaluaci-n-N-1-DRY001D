numero_acl = int(input("Ingrese el número de ACL IPv4: "))

if 1 <= numero_acl <= 99:
    print ("ACL Estándar")

elif 100 <= numero_acl <= 199:
    print ("ACL Extendida")

else:
    print ("El número no corresponde a una ACL válida")

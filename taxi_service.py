def totalfare(l):
    total=(l*10)+50
    return total
strtrips=input("trips=")
listtrips=[int(x) for x in strtrips.split(",")]
a=0
count=0
tf=0
for i in listtrips:
    count+=1
    a=totalfare(i)
    print(f"trip {count}:${a}")
    tf+=a
print(f"Total Fare:${tf}")


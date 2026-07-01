from kppy.database import KPDBv1, KPError
import binascii

#[115,100,120,122,120,100,115,122] 2d3cdc09e039d88928b9e988b9653ce5c294fe4b
#[0x73,0x64,0x78,0x7A,0x78,0x64,0x73,0x7A] = [] /\ () X () /\ [] X

l = binascii.unhexlify("2d3cdc09e039d88928b9e988b9653ce5c294fe4b")
db = KPDBv1("db.kdb", password=l)

db.load()
for g in db.groups:
	print(g.title)
	for e in g.entries:
		print(e.username)
		print(e.password)

# with open('dic.txt', 'r') as dic:
	# l = dic.readline()
	# while l:
		# try:
			# pwd, l = l.split(" ")
			# l = binascii.unhexlify(l[:-1])
			# db = KPDBv1("db.kdb", password=l)
			
			# db.load()
			# print(pwd)
			# print("OK")
			# break
		# except:
			# pass
		# l = dic.readline()
print('end')
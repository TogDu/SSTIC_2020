import subprocess

dic = ['Allo','Bruine','Crachin','Dour', 'Etudiant','Fransez','Gwrizienn','Hacktheplanet','Iliz','Jablus','Kerez','Lukachenn','Mabig','Nebeut','Oskeg','Postel','Quidditch','Roazhon','Sivi','Tabut','Ubuntu','Vaksin','Warantugin','Xkcd','Yaek','Zedig']

def bf(i):
	print(dic[i])
	for j in range(len(dic)):
		print(dic[j])
		for k in range(len(dic)):
			pwd = '%s%s%s'%(dic[i], dic[j], dic[k])
			p = subprocess.Popen(['./show_password','hashes.txt','chat'], stdin=subprocess.PIPE,stdout=subprocess.PIPE, stderr=subprocess.PIPE)
			outs, errs = p.communicate(pwd)
			if(len(outs) > 20):
				print(pwd)
				print(outs)
				return
	
# bf(17)	
p = subprocess.Popen(['./show_password','hashes.txt','meteo'], stdin=subprocess.PIPE,stdout=subprocess.PIPE)
outs, errs = p.communicate('AlloBruineCrachin')
print(outs)

pdd2='OskegLukachennMabig'
print(pdd2)
p = subprocess.Popen(['./show_password','hashes.txt','chat'], stdin=subprocess.PIPE,stdout=subprocess.PIPE)
outs, errs = p.communicate(pdd2)
print(outs)
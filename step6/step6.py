from Crypto.Hash import keccak
import binascii
import struct
import sys

def __ROL__(b):
	return (b << 1)&0xFF | b >> 7
	
#JS CRYPTO STUFF
def get_store_byidx(idx):
	keccak_hash = keccak.new(digest_bits=256)
	clear_idx = [ 0 ]*0x40
	clear_idx[0x3F] = 1
	clear_idx[0x1F] = idx
	clear_idx = bytes(clear_idx)
	keccak_hash.update(clear_idx)

	return  keccak_hash.hexdigest().upper()

def rollKey(xorKey, rollMask):
	for i in range(0x40):
		var1 = xorKey & rollMask;
		var2 = var1;
		
		for j in range(1, 0x40):
			var2 = var2 ^ (var1  >> j);
		
		xorKey = ((xorKey>>1)|(var2 <<0x3f) )& 0xffffffffffffffff
		
	return xorKey

def resolveQuad(h):
	a = 0x854e9fb4699ed8f22fd89ebe3f17f7f6
	b = 0xd677105721b51a080288a52f7aa48517
	c = -h 
	x = 0
	#a est pair 
	# donc a * x² est pair
	# donc b * x + c doit être pair
	for i in range(256):
		#deux cas
		if c %2 == 0:
			# c est pair, b étant impaire, x doit être pair
			# on peut écrire x  = 2 u 
			# a(2u)² + b(2u) + 2c' 
			# 4au² + 2bu + 2c' 
			# on réduit l'exposant et on divise par deux 
			c = c >> 1
			b = (2*b) >> 1
			a = (4*a) >> 1
		else:
			# c est impair, b étant impaire, x doit être impaire
			# on peut écrire x = 2u+1
			# a(2u+1)² + b(2u+1) + c 
			# a(4u²+4u+1) + b(2u+1) + c 
			# 4au² + (4a + 2b)u + a+b+c 
			c = (a + b + c) >> 1
			b = (4*a + 2*b) >> 1
			a = (4*a) >> 1
			# et on set le bit dans x
			x |= 1<<i
	
	x = x&0xffffffffffffffffffffffffffffffff
	return x
		
def recoverJSMsg(h, xorKey):

	h = binascii.unhexlify(h)[16:32]
	h1, h2 = struct.unpack('>2Q', h)
	h = h1<<64 | h2

	tmp = resolveQuad(h) ^ xorKey
	
	return tmp
	
def parseContractMeta(entry):
	h = binascii.unhexlify(entry)[4:]
	xorKey, rollMask, firstKey, idx = struct.unpack('>3QI', h)
	print('memory info')
	print('lastKey    : %x'%xorKey)
	print('rollMask   : %x'%rollMask)
	print('firstKey   : %x'%firstKey)
	print('init rand  : %x'%(firstKey^0x4d30442053515541))
	print('idx    : %x'%idx)
	
	return xorKey, rollMask, firstKey, firstKey^0x4d30442053515541 

def bfLastXor(input):
	for k in range(0x100):
		t2  = input
		for j in range(8):
			t2 = t2 ^ (k << (8*j))
			k = __ROL__(k)
		if isPrintable(t2):
			return struct.pack('Q', t2)
	
#CPP crypto ctuff
class Random():
	def __init__(self):
		self.seed = 0
		
	def setSeed(self, seed):
		seed = seed&0xFFFFFFFF
		s = (0x200000005 * seed) >> 0x40
		s = (((( seed - s) >>1) + s) >> 30)
		self.seed = seed - (0x7FFFFFFF * s)
	
	def rand(self, low, high):
		range = (high - low) + 1
		v8 = int(0x7FFFFFFD / range)
		v10 = v8 * range 
		v14 = 0x800000000
		while v10 <= v14 -1:
			v11 = (0x41A7 * self.seed)&0xFFFFFFFFFFFFFFFF
			v13 = ((0x200000005 * 0x41A7 * self.seed ) >> 0x40)&0xFFFFFFFFFFFFFFFF
			v14 = v11 - (0x7FFFFFFF * ((((v11 - v13) >> 1) + v13) >> 0x1E))
			self.seed = v14
		r = low + int((v14-1)/v8)
		return r

def isPrintable(a):
	for i in range(8):
		c = (a >> (i*8))&0xFF
		if c != 0 and (c < 0x20 or c > 0x7f):
			return 0
	return 1
	
def genShuffleList(seed):
	r = Random()
	r.setSeed( seed&0xFFFFFFFF)
	
	idx = list(range(0x20))
	for i in range(0x1F, -1, -1):
		idx1 = r.rand( 0, i)
		idx2 = idx[i]
		idx[i] = idx[idx1]
		idx[idx1] = idx2
		
	return idx

def genCPPKeys(seed, idx):
	cppKeys = []
	r = Random()
	r.setSeed( (seed+1)&0xFFFFFFFF)
	for j in range(0x20):
		k = 0
		for i in range(0x8):
			tmp = r.rand( 0, 0xFF)
			
			if idx[j] & (1<<(7-i)):
				tmp ^= 0x80
				
			k |= tmp<<(56-i*8)
		cppKeys.append(k)
		
	return cppKeys



if len(sys.argv) < 2:
	print('USAGE\n\t step6.py CONTRACT_MEMORY')
else:
	mem = {}	
	with open(sys.argv[1], 'r') as f:
		line = f.readline()
		while line:
			a = line.split(" ")
			mem[a[2]] = a[-1][:-1]
			line = f.readline()
		
	lastKey, rollMask, xKey, seed = parseContractMeta(mem["00"*32])
	
	print('\nrecovering message')
	idx = genShuffleList(seed)
	cppKeys = genCPPKeys(seed, idx)
	
	out = [b''] * 0x20
	for i in range(0x20):
		xKey = rollKey(xKey, rollMask)
		# print('%x'%cppKeys[i])
		tmp = recoverJSMsg(mem[get_store_byidx(i)], xKey) ^ cppKeys[i]
		out[idx[i]] = bfLastXor(tmp)
				
	print(b''.join(out))

		


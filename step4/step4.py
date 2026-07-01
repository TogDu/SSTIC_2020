import binascii

gLookup1 = [ 0x8AED2A, 0x6ABF71, 0x58809C, 0x0F4F3C7, 0x62E716, 0x0F38B4, 0x0DA56A7, 0x84D904, 0x5190CF, 0x0EF324E, 0x773892, 0x6CFBE5, 0x0F4BF8D, 0x8D8C31, 0x0D763DA, 0x6C80A, 0x0BB1185, 0x0EB4F7C, 0x7B5757, 0x0F59584, 0x90CFD4, 0x7D7C19, 0x0BB4215, 0x8D9554, 0x0F7B46B, 0x0CED55C, 0x4D79FD, 0x5F24D6, 0x613C31, 0x0C3839A, 0x2DDF8A, 0x9A276B, 0x0CFBFA1, 0x0C877C5, 0x6284DA, 0x0B79CD4, 0x0C2B329, 0x3D20E9, 0x0E5EAF0, 0x2AC60A, 0x0CC93ED, 0x874422, 0x0A52ECB, 0x238FEE, 0x0E5AB6A, 0x0DD835F, 0x0D1A075, 0x3D0A8F, 0x78E537, 0x0D2B95B, 0x0B79D8D, 0x0CAEC64, 0x2C1E9F, 0x23B829, 0x0B5C278, 0x0BF387, 0x37DF8B, 0x0B300D0, 0x1334A0, 0x0D0BD86, 0x45CBFA, 0x73A616, 0x0FFE39, 0x3C48CB, 0x0BBCA06, 0x0F0FF8, 0x0EC6D31, 0x0BEB5CC, 0x0EED7F2, 0x0F0BB08, 0x801716, 0x3BC60D, 0x0F45A0E, 0x0CB1BCD, 0x289B06, 0x0CBBFEA, 0x21AD08, 0x0E1847F, 0x3F7378, 0x0D56CED, 0x94640D, 0x6EF0D3, 0x0D37BE6, 0x7008E1, 0x86D1BF, 0x275B9B, 0x241DEB, 0x64749A, 0x47DFDF, 0x0B96632, 0x0C3EB06, 0x1B6472, 0x0BBF84C, 0x26144E, 0x49C2D0, 0x4C324E, 0x0F10DE5, 0x13D3F5, 0x114B8B, 0x5D374D, 0x93CB88, 0x79C7D5, 0x2FFD72, 0x0BA0AAE, 0x7277DA, 0x7BA1B4, 0x0AF1488, 0x0D8E836, 0x0AF1486, 0x5E6C37, 0x0AB6876, 0x0FE690B, 0x571121, 0x382AF3, 0x41AFE9, 0x4F77BC, 0x0F06C83, 0x0B8FF56, 0x75F097, 0x9074AD, 0x9A787B, 0x0C5B9BD, 0x4B0C59, 0x37D3ED, 0x0E4C3A7, 0x939621, 0x5EDAB1, 0x0F57D0B, 0x5A7DB4, 0x61DD8F, 0x3C7554, 0x0D0012, 0x1FD56E, 0x95F8C7, 0x31E9C4, 0x0D7221B, 0x0BED0C6, 0x2BB5A8, 0x7804B6, 0x79A0CA, 0x0A41D80, 0x2A4604, 0x0C311B7, 0x1DE3E5, 0x0C6B400, 0x0E024A6, 0x668CCF, 0x2E2DE8, 0x6876E4, 0x0F5C500, 0x0F0A9, 0x3B3AA7, 0x0E6342B, 0x302A0A, 0x47373B, 0x25F73E, 0x3B26D5, 0x69FE22, 0x91AD36, 0x0D6A147, 0x0D1060B, 0x871A28, 0x1F978, 0x376408, 0x2FF592, 0x0D9140D, 0x0B1E939, 0x9DF4B0, 0x0E14CA8, 0x0E88EE9, 0x110B2B, 0x0D4FA98, 0x0EED150, 0x0CA6DD8, 0x932245, 0x0EF7592, 0x0C703F5, 0x32CE3A, 0x30CD31, 0x0C070EB, 0x36B419, 0x5FF33F, 0x0B1C66C, 0x7D70F9, 0x391810, 0x7CE205, 0x1FED33, 0x0F6D1DE, 0x9491C7, 0x0DEA6A5, 0x0A442E1, 0x54C8BB, 0x6D8D03, 0x62803B, 0x0C248D4, 0x14478C, 0x2AFB07, 0x0FFE78E, 0x89B9FE, 0x0CA7E30, 0x60C08F, 0x0D61F8, 0x0E36801, 0x0DF66D1, 0x0D8F939, 0x2E52CA, 0x0EF0653, 0x199479, 0x0DF2BE6, 0x4BBAAB, 0x8CA8, 0x0A06FDA, 0x0CE9CE7, 0x48984, 0x5A082B, 0x0A36D61, 0x1E99F2, 0x0FBE724, 0x246D18, 0x0B54E33, 0x5CAC0D, 0x0D1AB9D, 0x0FD7988, 0x0A4B0C4, 0x558AA1, 0x194177, 0x20B6E1, 0x50CE2B, 0x927D48, 0x0D7256E, 0x445E33, 0x3CB757, 0x2B3BD0, 0x0FB274, 0x604318, 0x9CAC11, 0x6CEDC7, 0x0E771AE, 0x358FF, 0x752A3A, 0x6B6C79, 0x0A58A9A, 0x549B50, 0x0C58706, 0x90755C, 0x35E4E3, 0x6B5290, 0x38CA73, 0x3FD1AA, 0x0A8DAB4, 0x133D8, 0x320E0, 0x790968, 0x0C76546, 0x0B993F6, 0x00C8FF3B]

def __ROL4__(x, s):
	o = x << s
	o = (o&0xFFFFFFFF) | (o>>32)&0xFFFFFFFF
	
	return o&0xFFFFFFFF

def __ROL8__(x, s):
	o = x << s
	o = (o&0xFFFFFFFFFFFFFFFF) | (o>>64)&0xFFFFFFFFFFFFFFFF
	
	return o&0xFFFFFFFFFFFFFFFF

def shl(x, s):
	return (x << s)&0xFFFFFFFF

def f64(a):
	a = __ROL8__(a, 1)
	if a&0x1:
		a ^= 0x806
	return a
	
def GF_mul_mod( y_high, y_low, x_high,  x_low,):
	o64 = 0
	y = y_high<<32 | y_low
	x = x_high<<32 | x_low 
	# print('%x*%x'%(y, x))
	for i in range(64):
		if x&(1 << i):
			tmp64 = y
			for j in range(i):
				tmp64 = f64(tmp64)
			o64 ^= tmp64
						
	return o64>>32, o64 &0xFFFFFFFF  
	
def unround(k, a, b ):

	loc2_1 =  k[1] ^ b;
	loc2_2 = __ROL4__((loc2_1 + shl(gLookup1[loc2_1&0xFF],8))&0xFFFFFFFF , 11)
	in_1 = a ^ ((loc2_2 + shl(gLookup1[(loc2_2 + 0xB7E15162)&0xFF] , 8) + 0xB7E15162)&0xFFFFFFFF)
	
	loc1_1 = k[0] ^ in_1
	loc1_2 = __ROL4__((loc1_1  + shl(gLookup1[loc1_1&0xFF], 8))&0xFFFFFFFF, 11)
	in_0 = b ^ ((loc1_2 + shl(gLookup1[(loc1_2 + 0xB7E15162)&0xFF], 8) + 0xB7E15162)&0xFFFFFFFF)
	
	return in_0, in_1
	
def round(k, a, b ):
	loc1_1 = k[0] ^ a 
	loc1_2 = __ROL4__((loc1_1  + shl(gLookup1[loc1_1&0xFF], 8))&0xFFFFFFFF, 11)
	loc1 = b ^ ((loc1_2 + shl(gLookup1[(loc1_2 + 0xB7E15162)&0xFF], 8) + 0xB7E15162)&0xFFFFFFFF)

	loc2_1 =  k[1] ^ loc1
	loc2_2 = __ROL4__((loc2_1 + shl(gLookup1[loc2_1&0xFF],8))&0xFFFFFFFF , 11)
	loc2 = a ^ ((loc2_2 + shl(gLookup1[(loc2_2 + 0xB7E15162)&0xFF] , 8) + 0xB7E15162)&0xFFFFFFFF)
	
	return loc1, loc2 
	
def cipher(K, a, b):
	keys = [
		[K[0]			, K[0]^K[2]],
		[K[0]^K[2]^K[3]	, K[0]^K[3]],
		[K[4]			, K[5]],
		[K[6]			, K[7]],
		[K[1]			, K[1]^K[2]],
		[K[1]^K[2]^K[3]	, K[1]^K[3]]
	]

	b, a = round(keys[0], a, b)
	b, a = round(keys[1], a, b)
	# print('c1 : %x %x'%(a,b))
	a = a ^ keys[2][0]
	b = b ^ keys[2][1]
	# print('c2 : %x %x'%(a,b))
	b, a = GF_mul_mod(a, b, keys[3][0], keys[3][1])
	# print('c3 : %x %x'%(a,b))
	b, a = round(keys[4], a, b)
	b, a = round(keys[5], a, b )
	
	return b, a
	
def tests():
	#F64 is ^ commutative
	a = 0x3af243333a22f2a7
	b = 0xe75e4d65a7445e54
	print('xor')
	print('f(a)^f(b)   %x'%(f64(a)^f64(b)))
	print('f(a^b)      %x'%f64(a^b))

	print('and')
	print('f(a&b)    %x'%(f64(a&b)))
	print('f(a)&f(b) %x'%(f64(a)&f64(b)))

	print('f2 %x'%(f64(f64(a))))
	
#french keyset
# K = [
	# 0xEF2E3BD9,
	# 0x812C32C9,
	# 0x60185BDA,
	# 0x4E98AA1D,
	
	# 0x5AA1A279,
	# 0xC4D155DE,
	
	# 0x9A931C95,
	# 0xC34C24EC
# ]
#sage generated inverse mult
# K7p = 0xff2abf42
# K8p = 0x3f3332a3

#english keyset
K = [
		0x9FA34D35,
		0x072F53D1,
		0xD029FBE0,
		0xB518141C,
		
		0xBAE9857A,
		0xAEC563F3,
		
		0xEFDD1B42,
		0x92D2FC79
	]
	
K7p = 0x247f9823
K8p = 0xbebea5a8
K5p, K6p = GF_mul_mod( K[4], K[5], K[6], K[7])

Kdec = [
	K[1]^K[3],
	K[0]^K[3],
	K[2],
	K[3],
	K5p,
	K6p,
	K7p,
	K8p
]

a, b = cipher(K, 0x26, 0xB4C3A600)
print('cipher %x %x'%(a, b))
# E1877226  05165002
c = cipher(Kdec, a, b)
print('uncipher %x %x'%(c[0], c[1]))

import struct

def parseMeta(d):
	type, time1, time2, time, size_h, size_l, unk, unk2,name, short_name, fileType, flag, finder = struct.unpack('<I3Q4I260s6s2IH', d)
	
	i = 0
	for c in name:
		if c == 0:
			break
		i += 1
	name = name[:i]
	print('FILE')
	print('\t name : %s'%name)
	print('\t size : %x%x'%(size_h, size_l))
	
	return size_l, name

with open('exfiltr.bin', 'rb') as f:
	with open('out/flat', 'wb') as flat:
		data = f.read()
		

		
		iv_a = 0
		iv_b = 0
		
		meta = 0
		while meta < len(data):
			out = b''
			print('off %x'%meta)
			for i in range(meta, meta+0x140, 8):
				a, b = struct.unpack('II', data[i:i+8])
				c , d = cipher(Kdec, a, b)
				out += struct.pack('II', c^iv_a, d^iv_b)
				flat.write(struct.pack('II', c^iv_a, d^iv_b))
				iv_a = a
				iv_b = b
		
			fs, name = parseMeta(out)
			if fs % 8:
				fs += 8-(fs%8)
			
			# dump file
			out = b''
			for i in range(meta+0x140, meta+0x140 + fs, 8):
				a, b = struct.unpack('II', data[i:i+8])
				c , d = cipher(Kdec, a, b)
				out += struct.pack('II', c^iv_a, d^iv_b)
				flat.write(struct.pack('II', c^iv_a, d^iv_b))
				iv_a = a
				iv_b = b	
				
			with open('out/%s'%name.decode('utf-8'), 'wb') as o:
				o.write(out)
				
			meta += fs + 0x140 
			# if no dump get last block for next CBC
			iv_a, iv_b = struct.unpack('II', data[meta-8:meta])
		


		
		
		

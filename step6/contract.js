contract Contract {
    function main() 
	{ 
        if (msg.value;) 
		{ 
			revert(memory[0x00:0x00]); 
		}
     
        var var1 = code.length - 0x06c0;
        memory[0x80: 0x80 + var1] = code[0x06c0:0x06c0 + var1];
        memory[0x40:0x60] = var1 + 0x80;
    
        if (var1 < 0x20) 
		{
			revert(memory[0x00:0x00]); 
		}
    
        TD_setIndex(0x00);
        TD_setFirstKey(memory[0x80:0xA0] ^ 0x4d30442053515541);
        TD_setXorKey(getFirstKey());
        TD_setRollMask(0x5245205230305421);
		
        memory[0x00:0x059e] = code[0x0122:0x06c0];
        return memory[0x00:0x059e];
    }
}

contract Contract {
    function main() 
	{
        memory[0x40:0x60] = 0x80;
		
        if (msg.value) 
		{ 
			revert(memory[0x00:0x00]); 
		}
    
        if (msg.data.length < 0x04) 
		{ 
			revert(memory[0x00:0x00]); 
		}
    
        var msgType = msg.data[0x00:0x20] >> 0xe0;
    
		if (msgType == 0x26987b60) 
		{
			return currentIndex() & 0xffffffff;
		} 
		else if (msgType == 0x863b2769) 
		{
			return getXorKey() & 0xffffffffffffffff
		} 
		else if (msgType == 0xa67f8c90) 
		{
			rollKey();
			stop();
        } 
		else if (msgType == 0xb5b6d2a8) 
		{
            var var3 = msg.data.length - 0x04;
        
            if (var3 < 0x40) 
			{ 
				revert(memory[0x00:0x00]); 
			}
        
            StoreMessage(0x04, var3);
            stop();
        } 
		else if (msgType == 0xd1e8507b) 
		{
            var3 = msg.data.length - 0x04;
            if (var3 < 0x20) 
			{ 
				revert(memory[0x00:0x00]); 
			}
            return GetMessage(0x4, var3) & 0xffffffffffffffffffffffffffffffff;
        } 
		else if (msgType == 0xe1ef2878) 
		{
            return getFirstKey() & 0xffffffffffffffff;
        } 
		else if (msgType == 0xfe9272cc) 
		{
            return getRollMask() & 0xffffffffffffffff;
        } 
		else 
		{ 
			revert(memory[0x00:0x00]); 
		}
    }
    
    function StoreMessage(var dataOff, var dataLen) 
	{
        msgData = msg.data[dataOff : dataOff + 0x20] & 0xffffffffffffffff;
        msgSeed = msg.data[dataOff + 0x20: dataOff + 0x40] & 0xff;
    
        if (storage[0x00] & 0xffffffff >= 0x20) { revert(memory[0x00:0x00]); }
    
        var currRand = msgSeed & 0xff;

		for(var i =0; i< 8; i++)
		{
            msgData = msgData ^ (currRand << (i * 0x08));
            currRand = ( (currRand << 0x01) | (currRand >> 0x07);
		}
		
		rollKey();
		
		var temp1 = (msgData ^ getXorKey()) & 0xffffffffffffffff;
		
		memory[0x00:0x20] = currentIndex();
		memory[0x20:0x40] = 0x01;
		var temp2 = keccak256(memory[0x00:0x40]);
		storage[temp2] = ( (temp1 * temp1 * 0x854e9fb4699ed8f22fd89ebe3f17f7f6  + temp1 * 0xd677105721b51a080288a52f7aa48517) & 0xffffffffffffffffffffffffffffffff) | (storage[temp2] & ~0xffffffffffffffffffffffffffffffff);
		
		TD_setIndex(currentIndex+1);
		
		return;
    }
    
    function GetMessage(var arg0, var arg1) returns (var arg0) //GetMessage
	{
        arg0 = msg.data[arg0:arg0 + 0x20];
        memory[0x20:0x40] = 0x01;
        memory[0x00:0x20] = arg0;
        return storage[keccak256(memory[0x00:0x40])] & 0xffffffffffffffffffffffffffffffff;
    }
    
    function rollKey() {

        for(var i = 0, i < 0x40; i++)
		{
            var var1 = getXorKey() & getRollMask();
            var var2 = var1;
			
			for(var j = 1; j < 0x40; j++)
			{
                var2 = var2 ^ ((var1 & 0xffffffffffffffff) >> j);
            }	
			TD_setXorKey( (getXorKey() >> 0x01) | ((var2 & 0xffffffffffffffff) << 0x3f) );
        }
    }
	
	function currentIndex() returns (var r0) 
	{ 
		return storage[0x00] & 0xffffffff; 
	}
	
	function TD_setIndex(var idx) 
	{
		storage[0x00] = ( idx & 0xffffffff) | (storage[0x00] & ~0xffffffff);
	}
	
    function getXorKey() returns (var r0) 
	{ 
		return storage[0x00] / 0x0100 ** 0x14 & 0xffffffffffffffff; 
	}
	
	function TD_setXorKey(var key)
	{ 
		storage[0x00] = ( key & 0xffffffffffffffff) * 0x0100 ** 0x14 | (storage[0x00] & ~(0xffffffffffffffff * 0x0100 ** 0x14));
	}
	
    function getFirstKey() returns (var r0) 
	{ 
		return storage[0x00] / 0x0100 ** 0x04 & 0xffffffffffffffff; 
	}
	
	function TD_setFirstKey(var key)
	{ 
		storage[0x00] = ( key & 0xffffffffffffffff) * 0x0100 ** 0x04 | (storage[0x00] & ~(0xffffffffffffffff * 0x0100 ** 0x04));
	}
	   
    function getRollMask() returns (var r0) 
	{ 
		return storage[0x00] / 0x0100 ** 0x0c & 0xffffffffffffffff; 
	}
	
	function TD_setRollMask(var m)
	{ 
		storage[0x00] = ( key & 0xffffffffffffffff) * 0x0100 ** 0x0c | (storage[0x00] & ~(0xffffffffffffffff * 0x0100 ** 0x0c));
	}
}


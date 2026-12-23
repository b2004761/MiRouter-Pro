import hashlib,struct,sys,zlib,json
from pathlib import Path

def verify(b, *, fixture=False):
    def require(ok,key):
        if not ok: raise ValueError(key)
    require(64 < len(b) <= 0xf70000,'partition capacity')
    require(fixture or len(b)>=64+2*1024*1024,"below httpd minimum")
    magic,crc,ts,size,load,ep,dcrc,os,arch,kind,comp=struct.unpack_from('>7I4B',b)
    require(magic==0x27051956 and (os,arch,kind,comp)==(5,5,2,3),'MIPS Linux LZMA header')
    require(b[36:59].rstrip(b'\0')==b'MI-MINI','product')
    require(size+64==len(b),'length')
    require(zlib.crc32(b[:4]+bytes(4)+b[8:64])==crc,'header CRC')
    require(zlib.crc32(b[64:])==dcrc,'payload CRC')
    off=struct.unpack_from('>I',b,60)[0]
    require(64<off<=len(b)-96 and b[off:off+4]==b'hsqs','SquashFS offset')
    used=struct.unpack_from('<Q',b,off+40)[0]
    require(96<=used<=len(b)-off,'SquashFS length')
    if not fixture:
        require(struct.unpack_from("<HH",b,off+28)==(4,0),"SquashFS version")
    return dict(rootfs_used=used,below_target=len(b)<13*1024*1024,board='MI-MINI',size=len(b),remaining=0xf70000-len(b),rootfs=off,sha256=hashlib.sha256(b).hexdigest())

if __name__=='__main__':
    print(json.dumps(verify(Path(sys.argv[1]).read_bytes()),indent=2))

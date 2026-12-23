"""Exercise the verifier with upstream mkimage and an artificial, non-bootable payload."""
from verify import verify
from pathlib import Path
import struct,subprocess,sys,tempfile,zlib
mk=Path(sys.argv[1]).resolve()/'trunk/tools/mkimage'
subprocess.run(['make','-C',mk],check=True)
with tempfile.TemporaryDirectory() as folder:
    payload=Path(folder)/'data'
    img=Path(folder)/'test'
    payload.write_bytes(bytes(1024)+b'hsqs'+bytes(36)+struct.pack('<Q',96)+bytes(48))
    subprocess.run([mk/'mkimage','-A','mips','-O','linux','-T','kernel','-C','lzma','-a','80000000','-e','80000000','-k','1088','-n','MI-MINI','-V','3.4','3.9','-d',payload,img],check=True)
    b=img.read_bytes()
    try: verify(b)
    except ValueError as exc: assert "minimum" in str(exc)
    else: raise AssertionError("short image accepted")
    assert verify(b,fixture=True)['rootfs']==1088
    for pos in (0,4,12,29,36,60,100):
        bad=bytearray(b)
        bad[pos]^=1
        if pos!=4:
            bad[4:8]=bytes(4)
            bad[4:8]=struct.pack('>I',zlib.crc32(bad[:64]))
        try: verify(bad,fixture=True)
        except ValueError: continue
        raise AssertionError(pos)
    for bad in (b[:64],bytes(0xf70001)):
        try: verify(bad,fixture=True)
        except ValueError: continue
        raise AssertionError('size')
print('11 image tests passed')

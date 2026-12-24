"""Run the device script against mock commands, without root or network changes."""
from pathlib import Path
import tempfile,os,subprocess
with tempfile.TemporaryDirectory() as folder:
    p=Path(folder)
    for name,cmd in {'nvram':'echo "${MODE:-2}"','modprobe':':','tc':'echo tc "$@" >> "$LOG"','iptables':'echo iptables "$@" >> "$LOG"; [ "$3" != -D ]'}.items():
        tool=p/name
        tool.write_text('#!/bin/sh\n'+cmd+'\n')
        tool.chmod(0o755)
    (p/'eth1').mkdir()
    (p/'br0').mkdir()
    script=p/'mock'
    script.write_text(Path('src/mrqos').read_text().replace('/sys/class/net/',folder+'/').replace('/tmp/mrqos.active',folder+'/active'))
    script.chmod(0o755)
    log=p/'log'
    def run(*rules,mode='2'):
        return subprocess.run(['sh',script,'eth1',*rules],env=dict(PATH=folder+':'+os.environ['PATH'],LOG=str(log),MODE=mode),timeout=4).returncode
    good='192.168.2.5,20000,5000'
    assert run(good,mode='1') and run(good,good) and run('1.2.3.300,200,200') and run('1.2.3.4,1,10')
    assert not run('--up',mode='1')
    assert not log.exists()
    assert not run(good,'192.168.2.6,2000,500')
    assert not run('--down')
    assert not (p/'active').exists()
    (p/'active').write_text('apclii0\n')
    assert not run('--up',mode='1')
    assert not (p/'active').exists()
    assert 'tc qdisc show dev apclii0' in log.read_text()
    lines=log.read_text()
    for dev in ('br0','eth1'):
        for minor in ('10','11'):
            assert f'tc qdisc add dev {dev} parent 71:{minor} fq_codel limit 64 flows 64' in lines
    for s in ('dst 192.168.2.5/32','-s 192.168.2.6/32','5000kbit','20000kbit','--set-class 71:11'):
        assert s in lines
print('QoS mock tests passed')

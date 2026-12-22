"""Run in scratch directories. On Windows this exercises the shipped BAT through cmd.exe."""
import os
from pathlib import Path
import subprocess
import unittest
from tempfile import TemporaryDirectory

base=Path(__file__).resolve().parents[1]
license_text=(base/'ARL-1.0.txt').read_bytes()
license_markdown=(base/'templates/LICENSE.md').read_bytes()
windows=os.name=='nt'

class Apply(unittest.TestCase):
    def setUp(self):
        self.temp=TemporaryDirectory(prefix='arl test ')
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.lic=self.root/'LICENSE'

    def invoke(self,mode,confirm=None):
        if windows:
            return subprocess.run([str(base/'arl.bat'),mode],cwd=self.root,
                input=(confirm or '')+'\n',capture_output=True,text=True,timeout=15)
        if confirm is None:
            return subprocess.run(['/bin/sh','-s','--',mode],cwd=self.root,input=(base/'arl.sh').read_bytes(),
                start_new_session=True,capture_output=True,timeout=15)
        import pty,select,time
        pid,fd=pty.fork()
        if pid==0:
            os.chdir(self.root)
            with (base/'arl.sh').open('rb') as script:
                os.dup2(script.fileno(),0)
            os.execl('/bin/sh','sh','-s','--',mode)
        log=b''
        try:
            until=time.monotonic()+10
            while b'type REPLACE' not in log:
                if not select.select([fd],[],[],max(0,until-time.monotonic()))[0]:
                    os.kill(pid,9)
                    os.waitpid(pid,0)
                    self.fail('Prompt timed out')
                data=os.read(fd,4096)
                if not data:self.fail(log)
                log+=data
            os.write(fd,(confirm+'\n').encode())
            while time.monotonic()<until:
                done,status=os.waitpid(pid,os.WNOHANG)
                if done:break
                if select.select([fd],[],[],0.05)[0]:
                    try: log+=os.read(fd,4096)
                    except OSError: pass
            else:
                os.kill(pid,9)
                os.waitpid(pid,0)
                self.fail('Timed out after reply: '+repr(log))
            return subprocess.CompletedProcess(['sh'],os.waitstatus_to_exitcode(status),log)
        finally:
            os.close(fd)

    def test_new(self):
        r=self.invoke('new')
        self.assertEqual(r.returncode,0,r)
        self.assertEqual(self.lic.read_bytes(),license_text)
        self.assertNotEqual(self.invoke('new').returncode,0)
        self.assertEqual(self.invoke('replace').returncode,0)
        self.assertEqual(list(self.root.iterdir()),[self.lic])

    def test_missing(self):
        self.assertNotEqual(self.invoke('replace').returncode,0)
        self.assertNotEqual(self.invoke('invalid').returncode,0)
        self.assertEqual(list(self.root.iterdir()),[])

    def test_new_markdown(self):
        md=self.root/'LICENSE.md'
        r=self.invoke('new-md')
        self.assertEqual(r.returncode,0,r)
        self.assertEqual(md.read_bytes(),license_markdown)
        for mode in ('new','new-md'):
            self.assertNotEqual(self.invoke(mode).returncode,0)
        self.assertEqual(self.invoke('replace').returncode,0)
        self.assertEqual(md.read_bytes(),license_markdown)
        self.assertEqual(list(self.root.iterdir()),[md])

    def test_replace_plain(self):
        old=self.root/'COPYING.txt'
        old.write_bytes(b'old notice')
        self.assertNotEqual(self.invoke('new-md').returncode,0)
        self.assertEqual(old.read_bytes(),b'old notice')
        r=self.invoke('replace','REPLACE')
        self.assertEqual(r.returncode,0,r)
        self.assertEqual(old.read_bytes(),license_text)
        backups=list(self.root.glob('.arl-backup-*'))
        self.assertEqual(len(backups),1)
        self.assertEqual(backups[0].read_bytes(),b'old notice')

    def test_backup(self):
        old=self.root/'LiCenCe.Md'
        data=b'prior notice\r\nincluding non-ASCII bytes \xc3\xa9'
        old.write_bytes(data)
        self.assertNotEqual(self.invoke('new').returncode,0)
        self.assertNotEqual(self.invoke('replace','no').returncode,0)
        self.assertEqual(old.read_bytes(),data)
        self.assertEqual(list(self.root.iterdir()),[old])
        r=self.invoke('replace','REPLACE')
        self.assertEqual(r.returncode,0,r)
        self.assertEqual(old.read_bytes(),license_markdown)
        self.assertEqual(self.invoke('replace').returncode,0)
        backups=list(self.root.glob('.arl-backup-*'))
        self.assertEqual(len(backups),1)
        self.assertEqual(backups[0].read_bytes(),data)

    def test_ambiguous(self):
        self.lic.write_text('original')
        (self.root/'COPYING').write_text('second')
        for mode in ('new','new-md','replace'):
            self.assertNotEqual(self.invoke(mode).returncode,0)
        self.assertEqual(self.lic.read_text(),'original')
        self.assertEqual((self.root/'COPYING').read_text(),'second')

    def test_mixed(self):
        (self.root/'LICENSES').mkdir()
        self.assertNotEqual(self.invoke('new').returncode,0)
        self.assertFalse(self.lic.exists())

    @unittest.skipIf(windows,'Creating Windows symlinks can require elevation')
    def test_links(self):
        other=self.root/'other'
        other.write_text('protected')
        self.lic.symlink_to(other)
        for mode in ('new','new-md','replace'):
            self.assertNotEqual(self.invoke(mode).returncode,0)
        self.assertEqual(other.read_text(),'protected')
        self.assertTrue(self.lic.is_symlink())

    @unittest.skipIf(windows,'POSIX pipe behavior')
    def test_incomplete_and_corrupt(self):
        script=(base/'arl.sh').read_bytes()
        for mode,terms in [('new',license_text),('new-md',license_markdown)]:
            damaged=script.replace(terms,terms[:-1]+b'!\n')
            for data in [script[:len(script)//2],damaged]:
                subprocess.run(['sh','-s','--',mode],cwd=self.root,input=data,capture_output=True,timeout=10)
                self.assertEqual(list(self.root.iterdir()),[])

if __name__=='__main__':
    unittest.main()

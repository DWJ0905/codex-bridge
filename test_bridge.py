import json, pathlib, tempfile, unittest
from unittest.mock import patch
from bridge import Bridge, TOOLS

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.b=Bridge({'project':self.tmp.name,'log':str(pathlib.Path(self.tmp.name)/'log'),'codex':'definitely-missing-codex'})
    def tearDown(self): self.tmp.cleanup()
    def test_defaults(self):
        cmd=self.b.command(); self.assertIn('read-only',cmd); self.assertIn('never',cmd); self.assertNotIn('danger-full-access',cmd)
    def test_surrogate_prompt(self):
        with patch('bridge.threading.Thread'):
            job=self.b.start('中文\udc8d test')
        prompt=self.b.jobs[job['id']]['events'][0]['data']
        prompt.encode('utf8')
        self.assertIn('中文',prompt)
    def test_logging_failure_releases_slot(self):
        with patch.object(self.b,'event',side_effect=OSError('disk error')):
            with self.assertRaises(OSError): self.b.start('test')
        self.assertEqual(self.b.jobs,{})
    def test_resume(self):
        cmd=self.b.command('abc'); self.assertEqual(cmd[-3:],['resume','abc','-'])
        with self.assertRaises(KeyError): self.b.start('hello','unknown')
    def test_summary(self):
        self.b.cfg['sandbox']='workspace-write'
        self.assertIn('read-only',self.b.command(summary=True)); self.assertIn('--ephemeral',self.b.command(summary=True))
    def test_invalid(self):
        with self.assertRaises(ValueError): self.b.start('')
        self.b.cfg['sandbox']='invalid'
        with self.assertRaises(ValueError): self.b.command()
    def test_log_page_cancel(self):
        j={'id':'x','status':'running','events':[]}; self.b.jobs['x']=j
        self.b.event(j,'request','你好'); self.b.stop(j)
        self.assertEqual(self.b.call('codex_status',{'id':'x'})['status'],'cancelled')
        self.assertEqual(len(pathlib.Path(self.b.log).read_text(encoding='utf8').splitlines()),2)
        self.assertEqual(len(TOOLS),5)
if __name__=='__main__': unittest.main()


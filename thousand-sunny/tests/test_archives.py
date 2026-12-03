import json, subprocess, sys, tempfile, unittest
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
SCRIPT=BASE/'scripts'/'sunny_archives.py'
EXAMPLE=json.loads((BASE/'assets'/'delta.example.json').read_text())

class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name); self.p=self.root/'project'; self.p.mkdir(); self.delta=self.root/'delta.json'
    def tearDown(self): self.tmp.cleanup()
    def run_cmd(self,cmd,*args,ok=True):
        r=subprocess.run([sys.executable,str(SCRIPT),cmd,'--project',str(self.p),*args],capture_output=True,text=True)
        self.assertEqual(r.returncode,0 if ok else 1,r.stderr); return json.loads(r.stdout) if ok else r.stderr
    def write(self,d): self.delta.write_text(json.dumps(d)); return str(self.delta)
    def clone(self): return json.loads(json.dumps(EXAMPLE))
    def test_init_idempotent_and_private_excluded(self):
        self.assertEqual(len(self.run_cmd('init')['changed']),9); self.assertFalse((self.p/'.sunny'/'U-roger.md').exists()); self.assertEqual(self.run_cmd('init')['changed'],{})
    def test_dry_run_no_write(self):
        self.run_cmd('apply','--delta',self.write(self.clone()),'--dry-run'); self.assertFalse((self.p/'.sunny').exists())
    def test_apply_and_replay(self):
        d=self.write(self.clone()); self.run_cmd('apply','--delta',d); r=self.run_cmd('apply','--delta',d); self.assertEqual(r['changed'],{}); self.assertEqual(r['duplicate_entries_skipped'],['P/P-demo-001']); self.assertIn('demo-turn-001',(self.p/'.sunny/M-mission.md').read_text())
    def test_conflict_does_not_overwrite(self):
        d=self.clone(); self.run_cmd('apply','--delta',self.write(d)); path=self.p/'.sunny/P-project.md'; before=path.read_bytes(); d['entries'][0]['content']='changed'; self.run_cmd('apply','--delta',self.write(d),ok=False); self.assertEqual(path.read_bytes(),before)
    def test_all_validation_before_write(self):
        d=self.clone(); d['mission']['crew'].pop('Brook'); self.run_cmd('apply','--delta',self.write(d),ok=False); self.assertFalse((self.p/'.sunny').exists())
    def test_reject_private_store(self):
        d=self.clone(); d['entries'][0]['store']='U'; self.run_cmd('apply','--delta',self.write(d),ok=False); self.assertFalse((self.p/'.sunny').exists())
    def test_reject_obvious_secret(self):
        d=self.clone(); d['entries'][0]['content']='password: secretpassword123'; self.run_cmd('apply','--delta',self.write(d),ok=False); self.assertFalse((self.p/'.sunny').exists())
    def test_project_isolation(self):
        self.run_cmd('apply','--delta',self.write(self.clone())); other=self.root/'other'; other.mkdir(); self.p=other; self.run_cmd('init'); self.assertNotIn('P-demo-001',(other/'.sunny/P-project.md').read_text())
    def test_symlink_guard(self):
        target=self.root/'target'; target.mkdir(); (self.p/'.sunny').symlink_to(target,target_is_directory=True); self.run_cmd('init',ok=False); self.assertEqual(list(target.iterdir()),[])
    def test_mission_replacement_and_history(self):
        d=self.clone(); self.run_cmd('apply','--delta',self.write(d)); d['entries']=[]; d['mission']['turn_id']='demo-turn-002'; self.run_cmd('apply','--delta',self.write(d)); self.assertIn('P-demo-001',(self.p/'.sunny/P-project.md').read_text()); self.assertNotIn('demo-turn-001',(self.p/'.sunny/M-mission.md').read_text())

if __name__=='__main__': unittest.main()

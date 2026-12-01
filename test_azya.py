import io, tempfile, unittest
from pathlib import Path
from contextlib import redirect_stdout

class TeamTest(unittest.TestCase):
    def test_workflow(self):
        import azya
        calls=[]
        def reply(model, task, context):
            calls.append((model,task,context)); return 'Note from '+task
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            folder=azya.run('Build a calendar',Path(tmp),reply)
            self.assertEqual(len(calls),14)
            self.assertEqual(len(list(folder.glob('*.md'))),14)
            self.assertIn('Note from',str(calls[1][2]))
            self.assertGreater(len({c[0] for c in calls}),1)
    def test_skills(self):
        import azya
        with tempfile.TemporaryDirectory() as tmp:
            for host,base in [('codex','.agents'),('claude','.claude'),('antigravity','.agents')]:
                p=azya.install(host,Path(tmp)); self.assertEqual(p,Path(tmp,base,'skills','azya','SKILL.md'))
                self.assertIn('name: azya',p.read_text()); self.assertIn('Release',p.read_text())
            p.write_text('custom'); self.assertRaises(FileExistsError,azya.install,'codex',Path(tmp))

import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest


class LifecycleTest(unittest.TestCase):
    def test_create_update_handoff_and_report(self):
        source = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp:
            home = Path(temp)
            (home / 'work').mkdir()
            scripts = home / 'machine-flows/scripts'
            scripts.mkdir(parents=True)
            # The lifecycle deliberately calls the separate machine-flows report.
            (scripts / 'project-activity.py').write_text('print("report refreshed")\n')
            (home / 'machine-flows/repos').mkdir()
            machine = socket.gethostname()
            (home / 'machine-flows/repos/repos.toml').write_text(
                f'[repos.test]\npath="repo"\nmachines=["{machine}"]\n')
            env = dict(os.environ, HOME=temp)
            def run(*args, success=True):
                p = subprocess.run(args, env=env, capture_output=True, text=True)
                if success:
                    self.assertEqual(p.returncode, 0, p.stderr)
                return p
            repo = home / 'repo'
            run('git', 'init', '-q', str(repo))
            run('git', '-C', str(repo), '-c', 'user.name=Test', '-c',
                'user.email=test@example.invalid', 'commit', '--allow-empty', '-qm', 'base')
            cli = str(source / 'libexec/mach-worktree')
            wt = str(home / 'work/test--na-0-example')
            run(cli, 'create', '--repo', 'test', '--path', wt, '--branch', 'test-example',
                '--purpose', 'A test', '--owner', 'test')
            run(cli, 'update', '--path', wt, '--distinct', 'unique result')
            run(cli, 'handoff', '--path', wt, '--outcome', 'done', '--next', 'review')
            out = run(cli, 'show', '--project', 'test').stdout
            self.assertIn('unique result', out)
            self.assertIn('done', out)
            self.assertIn('paused', out)
            self.assertNotEqual(run(cli, 'describe', '--project', 'test', '--path', wt,
                                    '--purpose', 'overwrite', '--owner', 'test', success=False).returncode, 0)
            self.assertNotEqual(run(cli, 'create', '--repo', 'test', '--path', str(home / 'outside'),
                                    '--branch', 'other', '--purpose', 'test', '--owner', 'test',
                                    success=False).returncode, 0)


if __name__ == '__main__':
    unittest.main()

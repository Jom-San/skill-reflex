"""Two real local Git repositories. No credentials, installs or network."""
import io
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import skill_reflex as sr


@unittest.skipUnless(shutil.which('git'), 'Git install only')
class Updates(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        self.origin, self.app = root / 'upstream', root / 'local app'
        self.origin.mkdir()
        env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        env.update(GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull)
        self.use(patch.dict(os.environ, env, clear=True))
        self.git(self.origin, 'init', '-q')
        self.git(self.origin, 'symbolic-ref', 'HEAD', 'refs/heads/main')
        self.old = self.publish('pass')
        self.git(root, 'clone', '-q', self.origin.as_uri(), str(self.app))
        self.use(patch.object(sr, 'HERE', self.app))
        self.use(patch.object(sr, 'HOME', root / 'data'))
        self.use(patch.object(sr, 'OFFICIAL', self.origin.as_uri()))
        self.api = self.use(patch.object(sr, 'api'))
        self.err = self.use(redirect_stderr(io.StringIO()))
        self.out = self.use(redirect_stdout(io.StringIO()))
        self.new = self.publish('print("ready")')
        self.run_info = dict(head_sha=self.new, event='push', head_branch='main', conclusion='success',
                             head_repository={'full_name': 'Jom-San/skill-reflex'})
        self.api.return_value = {'workflow_runs': [self.run_info]}

    def use(self, cm):
        result = cm.__enter__()
        self.addCleanup(cm.__exit__, None, None, None)
        return result

    def git(self, repo, *args):
        return subprocess.check_output(['git', '-C', str(repo), *args], text=True).strip()

    def publish(self, program):
        (self.origin / 'skill_reflex.py').write_text(program + '\n', 'utf-8')
        self.git(self.origin, 'add', '.')
        self.git(self.origin, '-c', 'user.name=Tester', '-c', 'user.email=test@example.org', 'commit', '-qm', 'version')
        return self.git(self.origin, 'rev-parse', 'HEAD')

    def head(self):
        return self.git(self.app, 'rev-parse', 'HEAD')

    def test_update_makes_the_next_message_refresh(self):
        sr.save('last.json', {'at': sr.time.time(), 'changed': 0})
        sr.program('update')
        with patch('subprocess.Popen') as start:
            sr.refresh_if_old()
            start.assert_called_once()

    def test_explicit_choice_and_offline_rollback(self):
        sr.auto_update()
        self.api.assert_not_called()
        sr.save('config.json', {'words': False})
        self.assertEqual(sr.main(['auto-update', 'on']), 0)
        self.assertEqual(self.head(), self.old)
        sr.auto_update()
        self.assertEqual(self.head(), self.new)
        sr.auto_update()  # an unchanged refresh must not lose the previous revision
        self.api.side_effect = AssertionError('rollback is local')
        self.assertEqual(sr.main(['rollback']), 0)
        sr.auto_update()
        self.assertEqual(self.head(), self.old)
        self.assertEqual(sr.load('config.json', {}), {'words': False})
        self.assertEqual(sr.main(['status']), 0)
        self.assertIn('auto-update off', self.out.getvalue())

    def test_manual_update_and_stale_rollback(self):
        sr.program('update')
        self.assertEqual(self.head(), self.new)
        self.api.assert_not_called()
        self.git(self.app, 'checkout', '-q', '--detach', self.old)
        with self.assertRaises(RuntimeError): sr.program('rollback')
        self.assertEqual(self.head(), self.old)

    def test_no_opt_in_for_fork_or_plugin(self):
        self.git(self.app, 'remote', 'set-url', 'origin', str(self.app))
        with self.assertRaises(RuntimeError): sr.program('on')
        with patch.object(sr, 'HERE', self.app.parent):
            with self.assertRaises(RuntimeError): sr.program('on')

    def test_no_unverified_upgrade(self):
        sr.program('on')
        for reply in ({}, [], {'workflow_runs': [None]}, {'workflow_runs': [dict(self.run_info, conclusion='failure')]},
                      {'workflow_runs': [dict(self.run_info, head_repository=None)]},
                      {'workflow_runs': [dict(self.run_info, head_sha='0' * 40)]}):
            self.api.return_value = reply
            sr.auto_update()
            self.assertEqual(self.head(), self.old)
        self.api.side_effect = OSError('offline')
        sr.auto_update()
        self.assertEqual(self.head(), self.old)

    def test_the_daily_list_does_not_hold_up_a_tested_version(self):
        """The robot's commit of the list gets no test run of its own, and until 31 December 2026 it kept every automatic update waiting."""
        sr.program('on')
        (self.origin / 'starter.json').write_text('{}\n', 'utf-8')
        listed = self.publish('print("ready")')
        self.assertIn('Updated', sr.program('auto'))
        self.assertEqual((self.head(), sr.program('auto')), (self.new, 'Already up to date'))
        self.assertNotEqual(listed, self.new)

    def test_tested_commit_must_still_be_on_main(self):
        sr.program('on')
        self.git(self.app, 'fetch', '-q', self.origin.as_uri(), 'main')
        self.git(self.origin, 'checkout', '-qb', 'replacement', self.old)
        (self.origin / 'starter.json').write_bytes(b'{}')
        self.publish('print("ready")')
        self.git(self.origin, 'branch', '-f', 'main')
        with self.assertRaisesRegex(RuntimeError, 'waiting for passing tests'): sr.program('auto')
        self.assertEqual(self.head(), self.old)

    def test_dirty_tree_never_overwritten(self):
        sr.program('on')
        path = self.app / 'skill_reflex.py'
        path.write_text('local work', 'utf-8')
        sr.auto_update()
        self.assertEqual(path.read_text('utf-8'), 'local work')
        self.git(self.app, 'restore', 'skill_reflex.py')
        sr.auto_update()
        (self.app / 'notes').touch()
        with self.assertRaises(RuntimeError): sr.program('rollback')
        self.assertEqual(self.head(), self.new)

    def test_failed_startup_leaves_working_version(self):
        sr.program('on')
        self.run_info['head_sha'] = self.publish('raise RuntimeError("broken")')
        sr.auto_update()
        self.assertEqual(self.head(), self.old)
        self.assertEqual((self.app / 'skill_reflex.py').read_text(), 'pass\n')

    def test_off_and_uninstall(self):
        sr.program('on')
        sr.program('off')
        sr.auto_update()
        sr.program('on')
        (sr.HOME / 'stop').touch()
        sr.auto_update()
        self.api.assert_not_called()
        self.assertNotIn('error', sr.updates())


    def test_changed_origin_and_non_boolean_consent(self):
        sr.program('on')
        self.git(self.app, 'remote', 'set-url', 'origin', self.app.as_uri())
        sr.auto_update(quiet=True)
        self.assertIn('official', sr.updates()['error'])
        self.assertEqual(self.head(), self.old)
        self.git(self.app, 'remote', 'set-url', 'origin', self.origin.as_uri())
        sr.save('updates.json', dict(sr.updates(), enabled='true'))
        sr.auto_update()
        self.api.assert_not_called()

    def test_lock_and_interrupted_upgrade(self):
        sr.program('on')
        with (self.app / '.git/skill-reflex.lock').open('a+b') as lock:
            self.assertTrue(sr.try_lock(lock))
            sr.auto_update()
            self.api.assert_not_called()
        def cancel(*args):
            (sr.HOME / 'stop').touch()
            return self.api.return_value
        self.api.side_effect = cancel
        sr.auto_update()
        self.assertEqual(self.head(), self.old)
        self.assertNotIn('error', sr.updates())

    def test_failed_manual_update_returns_failure(self):
        self.git(self.app, 'remote', 'remove', 'origin')
        self.assertEqual(sr.main(['update']), 1)
        self.assertEqual(self.head(), self.old)
        self.assertNotIn('Updated', self.out.getvalue())

    def test_status_requires_exact_rollback_and_clears_old_error(self):
        sr.program('update')
        sr.save('updates.json', dict(sr.updates(), installed=self.new[:12], error='last failure'))
        self.assertEqual(sr.main(['update']), 0)
        self.assertEqual(sr.main(['status']), 0)
        self.assertNotIn('Rollback available', self.out.getvalue())
        self.assertNotIn('last failure', self.out.getvalue())

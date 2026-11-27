import curses
import importlib.machinery
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader('multitool', str(ROOT / 'multitool'))
spec = importlib.util.spec_from_loader(loader.name, loader)
m = importlib.util.module_from_spec(spec)
loader.exec_module(m)


class Screen:
    def __init__(self, keys, size=(24, 90)):
        self.keys = iter(keys)
        self.size = size
        self.text = []
    def getmaxyx(self): return self.size
    def erase(self): pass
    def addnstr(self, y, x, text, width, attr): self.text.append(text)
    def refresh(self): pass
    def get_wch(self): return next(self.keys)


class MultitoolTests(unittest.TestCase):
    def setUp(self):
        m.MENU_POSITIONS.clear()
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_config_rejects_invalid_commands_and_ports(self):
        path = self.root / 'config.json'
        for data in [[], {'tools': 'oops'}, {'tools': [{'name': 'x', 'command': 'echo x'}]},
                     {'previews': {'site': {'command': ['hugo'], 'port': 0, 'marker': 'site'}}},
                     {'previews': {'site': {'command': ['hugo'], 'port': 1313}}}]:
            path.write_text(json.dumps(data))
            with self.assertRaises(ValueError): m.load_config(path)
        self.assertEqual(m.load_config(self.root / 'missing')['tools'], [])
        m.load_config(ROOT / 'config.example.json')

    @patch.object(m.curses, 'has_colors', return_value=False)
    @patch.object(m.curses, 'curs_set')
    def test_search_matches_description_and_enter_opens(self, *_):
        screen = Screen(['/', 'r', 'e', 's', 'e', 'a', 'u', '\n'])
        self.assertEqual(m.menu(screen, [('Scanner', 'Réseau local', 'scan'), ('Autre', 'Autre', 'other')], 'Search'), 'scan')

    @patch.object(m.curses, 'has_colors', return_value=False)
    @patch.object(m.curses, 'curs_set')
    def test_return_selection_numbers_resize_and_empty_results(self, *_):
        entries = [('A', 'Alpha', 'a'), ('B', 'Beta', 'b')]
        self.assertEqual(m.menu(Screen([curses.KEY_DOWN, '\n']), entries, 'Keep'), 'b')
        self.assertEqual(m.menu(Screen(['\n']), entries, 'Keep'), 'b')
        self.assertEqual(m.menu(Screen(['1', '\n'], (8, 30)), entries, 'Number'), 'a')
        self.assertIsNone(m.menu(Screen([curses.KEY_RESIZE, '/', 'z', '\n', '\x1b', '\x1b']), entries, 'Empty'))
        self.assertIsNone(m.menu(Screen(['q']), [], 'None'))

    def test_public_defaults_and_disabled_examples(self):
        default = m.load_config(self.root / 'missing.json')
        example = m.load_config(ROOT / 'config.example.json')
        for config in (default, example):
            self.assertEqual([entry[0] for entry in m.home_entries(config)],
                             ['Ouvrir Documents', 'Personnaliser'])
        example['tools'][0]['enabled'] = True
        self.assertIn(example['tools'][0]['name'], [entry[0] for entry in m.home_entries(example)])
        self.assertNotIn(example['tools'][1]['name'], [entry[0] for entry in m.home_entries(example)])
        self.assertEqual(m.home_entries(example)[-1][0], 'Personnaliser')
        self.assertIsNone(m.preview_spec(self.root / 'mon-site', example))

    def test_project_list_and_custom_preview(self):
        (self.root / 'Z').mkdir()
        (self.root / 'Alpha').mkdir()
        (self.root / '.hidden').mkdir()
        config = {'projects_dir': str(self.root), 'previews': {'Alpha': {'command': ['hugo'], 'port': 1314, 'marker': 'Alpha'}}}
        self.assertEqual([x[0] for x in m.project_list(config)], ['Alpha', 'Z'])
        self.assertEqual(m.preview_spec(self.root / 'Alpha', config)['port'], 1314)

    def test_existing_server_and_conflict(self):
        spec = {'command': ['unused'], 'port': 1313, 'marker': 'unique site'}
        response = Mock(status=200)
        response.read.return_value = b'unique site'
        response.__enter__ = Mock(return_value=response)
        response.__exit__ = Mock(return_value=False)
        with patch.object(m.socket, 'create_connection'), patch.object(m, 'urlopen', return_value=response), patch.object(m, 'run_command') as browser, patch.object(m.subprocess, 'Popen') as launch:
            m.preview(self.root, spec)
            browser.assert_called_once()
            launch.assert_not_called()
            response.read.return_value = b'other service'
            browser.reset_mock()
            with self.assertRaises(OSError): m.preview(self.root, spec)
            browser.assert_not_called()

    def test_preview_real_http_start_and_interrupt_cleanup(self):
        # The server binds to an ephemeral port chosen for this test only.
        with m.socket.socket() as probe:
            probe.bind(('127.0.0.1', 0))
            port = probe.getsockname()[1]
        (self.root / 'index.html').write_text('unique-test-preview')
        spec = {'command': [sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1'], 'port': port, 'marker': 'unique-test-preview'}
        spawned = []
        real_popen = subprocess.Popen
        def launch(*args, **kwargs):
            proc = real_popen(*args, **kwargs, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            spawned.append(proc)
            return proc
        with patch.object(m.subprocess, 'Popen', side_effect=launch), patch.object(m, 'run_command', side_effect=KeyboardInterrupt) as browser:
            with self.assertRaises(KeyboardInterrupt): m.preview(self.root, spec)
            browser.assert_called_once_with(['/usr/bin/open', f'http://127.0.0.1:{port}/'])
        self.assertIsNotNone(spawned[0].poll())
        with self.assertRaises(OSError): m.socket.create_connection(('127.0.0.1', port), timeout=0.5)

    def test_start_failure_also_cleans_up(self):
        proc = Mock(pid=9999999, returncode=1)
        proc.poll.return_value = 1
        with patch.object(m.socket, 'create_connection', side_effect=ConnectionRefusedError), patch.object(m, 'executable', return_value=True), patch.object(m.subprocess, 'Popen', return_value=proc), patch.object(m, 'stop_process') as stop, patch.object(m, 'run_command') as browser:
            with self.assertRaises(OSError): m.preview(self.root, {'command': ['test'], 'port': 1313, 'marker': 'test'})
            stop.assert_called_once_with(proc)
            browser.assert_not_called()


if __name__ == '__main__':
    unittest.main()

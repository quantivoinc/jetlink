"""
Copyright (c) 2026-, Zeph Leggett.

This file is part of jetlink and is licensed under the MIT License.
See the LICENSE file in the root directory for more details.

The ncm drop-in replaces the unit's command line, so the two must change together.
"""
from __future__ import annotations

from pathlib import Path

from jetlink.openpilot.interface import NCM_DIAL

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'


def exec_start(path: Path) -> str:
  return [line for line in path.read_text().splitlines() if line.startswith('ExecStart=') and line != 'ExecStart='][-1]


def test_the_drop_in_is_the_units_command_listening_on_the_jetsons_usb_network():
  unit = exec_start(SCRIPTS / 'jetlink-server.service')
  host, port = NCM_DIAL
  assert port == 5599, "the server's default port, which the drop-in does not name"
  expected = (unit.replace('--usb ', f'--usb --listen --host {host} ', 1)
              .replace('--sleep-after ${JETLINK_SLEEP_AFTER}', '--sleep-after 0', 1))
  assert expected != unit
  assert exec_start(SCRIPTS / 'jetlink-server-ncm.conf') == expected

#!/usr/bin/python3
# -----------------------------------------------------------------------------
#  The Python HSM dispatcher
#
#  The tests of the conventions: the ASCII names, the convention comments
#
#  Copyright (C) 2026 Alexey Fedoseev <aleksey@fedoseev.net>
#
#  This program is free software; you can redistribute it and/or
#  modify it under the terms of the GNU Lesser General Public
#  License as published by the Free Software Foundation; either
#  version 3 of the License, or (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
#  Lesser General Public License for more details.
#
#  You should have received a copy of the GNU Lesser General Public License
#  along with this program. If not, see https://www.gnu.org/licenses/
#
#  -----------------------------------------------------------------------------

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hsmd.conventions as conv  # pylint: disable=wrong-import-position


class Machine:  # pylint: disable=too-few-public-methods
    """The comments of a machine, as the reader keeps them."""

    def __init__(self, comments, informal):
        self.comments = comments
        self.informal = informal


def test_normalize():
    cases = [('GLOBAL_INITIALIZATION:', conv.SECTION_INIT),
             ('  Init   Scripts ', conv.SECTION_SCRIPTS),
             ('SM Constructor Arguments', conv.SECTION_ARGUMENTS),
             ('Loop', conv.SECTION_LOOP)]
    bad = [(key, conv.normalize(key)) for key, value in cases if conv.normalize(key) != value]
    return str(bad) if bad else None


def test_names():
    cases = [(conv.ascii_name, 'Отсчет', 'Otschet'),
             (conv.ascii_name, 'Red Won', 'Red_Won'),
             (conv.ascii_name, '2nd state', '_2nd_state'),
             (conv.ascii_name, 'Café', 'Cafe'),
             (conv.ascii_name, '!!', 'x'),
             (conv.identifier, 'a-b c', 'a_b_c'),
             (conv.latin, 'Щука', 'Shchuka')]
    bad = [(text, function(text)) for function, text, value in cases if function(text) != value]
    return str(bad) if bad else None


def test_sections():
    first = Machine([('Global Initialization', '\nint a;\n\n'), ('loop', 'a++;'),
                     ('Prompt', 'not a section')],
                    ['GLOBAL_INITIALIZATION:\nint b;'])
    second = Machine([('Loop', 'b++;  ')], ['just a note'])
    got = conv.sections([first, second])
    expected = {conv.SECTION_INIT: ['int a;', 'int b;'], conv.SECTION_LOOP: ['a++;', 'b++;']}
    return None if got == expected else str(got)


def main():
    failed = 0
    for name, case in [('normalize', test_normalize), ('names', test_names),
                       ('sections', test_sections)]:
        problem = case()
        if problem:
            print('FAIL {}: {}'.format(name, problem))
            failed += 1
        else:
            print('ok   {}'.format(name))
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())

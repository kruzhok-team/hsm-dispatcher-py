# -----------------------------------------------------------------------------
#  The Python HSM dispatcher
#
#  The conventions of the code generators: the ASCII names, the convention comments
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

import re
import unicodedata

# the convention comments: the key is the name of a formal comment or the
# first line of an informal one, normalised by normalize()
SECTION_INIT = 'global initialization'
SECTION_SCRIPTS = 'init scripts'
SECTION_ARGUMENTS = 'arguments'
SECTION_LOOP = 'loop'
SYNONYMS = {'sm constructor arguments': SECTION_ARGUMENTS}
SECTIONS = (SECTION_INIT, SECTION_SCRIPTS, SECTION_ARGUMENTS, SECTION_LOOP)

# the Latin spelling of the Cyrillic letters in the generated names
CYRILLIC = {
    'а': 'a', 'б': 'b', 'в': 'v', 'г': 'g', 'д': 'd', 'е': 'e', 'ё': 'yo', 'ж': 'zh',
    'з': 'z', 'и': 'i', 'й': 'y', 'к': 'k', 'л': 'l', 'м': 'm', 'н': 'n', 'о': 'o',
    'п': 'p', 'р': 'r', 'с': 's', 'т': 't', 'у': 'u', 'ф': 'f', 'х': 'kh', 'ц': 'ts',
    'ч': 'ch', 'ш': 'sh', 'щ': 'shch', 'ъ': '', 'ы': 'y', 'ь': '', 'э': 'e', 'ю': 'yu',
    'я': 'ya', 'і': 'i', 'ї': 'yi', 'є': 'ye', 'ґ': 'g', 'ў': 'u',
}


def normalize(key):
    """The key of a convention comment: case, underscores and the trailing
    colon do not matter."""
    key = ' '.join(key.strip().rstrip(':').lower().replace('_', ' ').split())
    return SYNONYMS.get(key, key)


def sections(machines, keys=SECTIONS):
    """The convention comments of the machines: key -> the lines, every
    machine in the document order, a repeated key appended; the leading and
    the trailing empty lines of a comment dropped."""
    result = {}

    def add(key, lines):
        key = normalize(key)
        if key not in keys:
            return
        while lines and not lines[0].strip():
            lines = lines[1:]
        while lines and not lines[-1].strip():
            lines = lines[:-1]
        result.setdefault(key, []).extend(line.rstrip() for line in lines)

    for machine in machines:
        for name, body in machine.comments:
            add(name, body.split('\n'))
        for body in machine.informal:
            lines = body.split('\n')
            add(lines[0], lines[1:])
    return result


def latin(text):
    """The text in Latin letters: the Cyrillic ones spelled by CYRILLIC, the
    others without their accents."""
    chars = []
    for char in text:
        lower = char.lower()
        if lower in CYRILLIC:
            spelling = CYRILLIC[lower]
            chars.append(spelling.capitalize() if char != lower else spelling)
        else:
            chars.append(''.join(c for c in unicodedata.normalize('NFKD', char)
                                 if not unicodedata.combining(c)))
    return ''.join(chars)


def identifier(text):
    """The text with every character but the ASCII letters, digits and
    underscores replaced by an underscore."""
    return re.sub(r'[^0-9A-Za-z_]', '_', latin(text))


def ascii_name(text):
    """An ASCII identifier made of the text: the name of an element, an event."""
    name = re.sub(r'[^0-9A-Za-z]+', '_', latin(text)).strip('_') or 'x'
    return '_' + name if name[0].isdigit() else name

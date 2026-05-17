import os
import re
import string
import unicodedata

QMK_KEYMAPS = 'qmk_firmware/quantum/keymap_extras'

QMK_ABBRVS = {
    'KC_MINS': 'KC_MINUS',
    'KC_EQL': 'KC_EQUAL',
    'KC_LBRC': 'KC_LEFT_BRACKET',
    'KC_RBRC': 'KC_RIGHT_BRACKET',
    'KC_BSLS': 'KC_BACKSLASH',
    'KC_NUHS': 'KC_NONUS_HASH',
    'KC_SCLN': 'KC_SEMICOLON',
    'KC_QUOT': 'KC_QUOTE',
    'KC_GRV': 'KC_GRAVE',
    'KC_COMM': 'KC_COMMA',
    'KC_SLSH': 'KC_SLASH',
    'KC_NUBS': 'KC_NONUS_BACKSLASH',
}

QMK_KEYCODES = [
    *('KC_'+d for d in string.digits),
    *('KC_'+l for l in string.ascii_uppercase),
    'KC_MINUS',
    'KC_EQUAL',
    'KC_LEFT_BRACKET',
    'KC_RIGHT_BRACKET',
    'KC_BACKSLASH',
    'KC_NONUS_HASH',
    'KC_SEMICOLON',
    'KC_QUOTE',
    'KC_GRAVE',
    'KC_COMMA',
    'KC_DOT',
    'KC_SLASH',
    'KC_NONUS_BACKSLASH',
]


NUMBERS = ('ZERO', 'ONE', 'TWO', 'THREE', 'FOUR', 'FIVE', 'SIX', 'SEVEN', 'EIGHT', 'NINE')

ACCENT_TO_QMK = {
    'GRAVE': ('GR', 'GRV'),
    'ACUTE': ('AC', 'ACU'),
    'CIRCUMFLEX': ('CI', 'CIR',),
    'TILDE': ('TIL',),
    'DIAERESIS': ('DI', 'DIA',),
    'CEDILLA': ('CE', 'CED',),
    'MACRON': ('MAC',),
    'BREVE': ('BRV',),
    'OGONEK': ('OG', 'OGO'),
    'DOT ABOVE': ('DT', 'DOT'),
    'CARON': ('CAR',),
    'RING ABOVE': ('RI', 'RNG',),
    'STROKE': ('ST', 'STR'),
    'MIDDLE DOT': ('MDT',),
    'DOUBLE ACUTE': ('DAC',),
}

CODEPOINTS_SYMBOLS = {
    'ACUT': '´',
    'AEQL': '≈',
    'AMPR': '&',
    'APPL': '',
    'ASTR': '*',
    'AT': '@',
    'BREV': '˘',
    'BRKP': '¦',
    'BSLS': '\\',
    'BULT': '•',
    'CARN': 'ˇ',
    'CEDL': '¸',
    'CENT': '¢',
    'CIRC': '^',
    'COLN': ':',
    'COMM': ',',
    'COPY': '©',
    'CURR': '¤',
    'DACU': '˝',
    'DAGG': '†',
    'DARR': '↓',
    'DCIR': '^',
    'DDAG': '‡',
    'DGRV': '`',
    'DEG': '°',
    'DIAE': '¨',
    'DIV': '÷',
    'DLQU': '„',
    'DLR': '$',
    'DLSI': 'ı',
    'DOT': '.',
    'DOTA': '˙',
    'DQUO': '"',
    'ELLP': '…',
    'ENOT': '♪',
    'EQL': '=',
    'EURO': '€',
    'EXLM': '!',
    'FEIG': '⅝',
    'FHK': 'ƒ',
    'FORD': 'ª',
    'FRSL': '⁄',
    'GRV': '`',
    'GTEQ': '≥',
    'HALF': '½',
    'HASH': '#',
    'HRYV': '₴',
    'HRZB': '―',
    'IEXL': '¡',
    'INCR': '∆',
    'INFN': '∞',
    'INTG': '∫',
    'IQUE': '¿',
    'LABK': '<',
    'LARR': '←',
    'LBRC': '[',
    'LCBR': '{',
    'LDAQ': '«',
    'LDQU': '“',
    'LOZN': '◊',
    'LPRN': '(',
    'LSAQ': '‹',
    'LSQU': '‘',
    'LTEQ': '≤',
    'MACR': '¯',
    'MDDT': '·',
    'MDSH': '—',
    'MICR': 'µ',
    'MINS': '-',
    'MORD': 'º',
    'MUL': '×',
    'NARP': '∏',
    'NARS': '∑',
    'NDSH': '–',
    'NEQL': '≠',
    'NOT': '¬',
    'OGON': '˛',
    'OMEG': 'Ω',
    'PARA': '¶',
    'PCMM': ',',
    'PDIF': '∂',
    'PDOT': '.',
    'PERC': '%',
    'PERM': '‰',
    'PI': 'π',
    'PILC': '¶',
    'PIPE': '|',
    'PLMN': '±',
    'PLUS': '+',
    'PND': '£',
    'QRTR': '¼',
    'QUES': '?',
    'QUOT': '\'',
    'RABK': '>',
    'RARR': '→',
    'RBRC': ']',
    'RCBR': '}',
    'RDAQ': '»',
    'RDQU': '”',
    'REGD': '®',
    'RNGA': '°', # Right for icelandic, ˚ may be more correct for others
    'RPRN': ')',
    'RSAQ': '›',
    'RSQU': '’',
    'SCLN': ';',
    'SECT': '§',
    'SEIG': '⅞',
    'SHYP': '­',
    'SLQU': '‚',
    'SLSH': '/',
    'SQRT': '√',
    'SS': 'ß',
    'STIL': '˜',
    'SUP1': '¹',
    'SUP2': '²',
    'SUP3': '³',
    'TEIG': '⅜',
    'TILD': '~',
    'TM': '™',
    'TQTR': '¾',
    'UARR': '↑',
    'UNDS': '_',
    'YEN': '¥',
    'LQOT': '«',
    'RQOT': '»',
    'LT': '<',
    'GT': '>',
    'SPC': ' ',
    'NUM': '№',
    'SCOM': 'ș',
    'TCOM': 'ț',
    'ZWNJ': '\u200C',
    'ZWJ': '\u200D',
    'NBSP': '\u0020',
    'APSN': 'ŉ',
    'NUBS': '\\',
    'WON': '₩',
}

CYRILLIC_EXTRA = {
    'HARD': 'ъ',
    'HE': 'г',
    'KHA': 'х',
    'SHCH': 'щ',
    'SHTI': 'й',
    'SOFT': 'ь',
    'YE': 'є',
    'YO': 'ё',
    'YOT': 'й',
}

GREEK_ABBRVS = {
    'ALPHA': 'ALPH',
    'DELTA': 'DELT',
    'EPSILON': 'EPSL',
    'FINAL SIGMA': 'FSIG',
    'GAMMA': 'GAMM',
    'KAPPA': 'KAPP',
    'LAMDA': 'LAMB',
    'OMEGA': 'OMEG',
    'OMICRON': 'OMCR',
    'SIGMA': 'SIGM',
    'THETA': 'THET',
    'UPSILON': 'UPSL',
}

HEBREW_ABBRVS = {
    'DALET': 'DALT',
    'FINAL KAF': 'FKAF',
    'FINAL MEM': 'FMEM',
    'FINAL NUN': 'FNUN',
    'FINAL PE': 'FPE',
    'FINAL TSADI': 'FTSD',
    'GIMEL': 'GIML',
    'LAMED': 'LAMD',
    'SAMEKH': 'SMKH',
    'TSADI': 'TSDI',
    'ZAYIN': 'ZAYN',
}

FARSI_NAMES = {
    'AIN': 'EYN',
    'ALEF WITH HAMZA ABOVE': 'HMZO',
    'ALEF WITH HAMZA BELOW': 'HMZU',
    'ALEF WITH MADDA ABOVE': 'MALF',
    'ALEF': 'ALEF',
    'BEH': 'BE',
    'DAD': 'ZAD',
    'DAL': 'DAL',
    'FEH': 'FE',
    'GAF': 'GAF',
    'GHAIN': 'GHYN',
    'HAH': 'HEJ',
    'HAMZA': 'HMZ',
    'HEH': 'HE',
    'JEEM': 'JIM',
    'JEH': 'JEH',
    'KAF': 'KAFA',
    'KEHEH': 'KAF',
    'KHAH': 'KHE',
    'LAM': 'LAM',
    'MEEM': 'MIM',
    'NOON': 'NOON',
    'PEH': 'PE',
    'QAF': 'QAF',
    'REH': 'RE',
    'SAD': 'SAD',
    'SEEN': 'SIN',
    'SHEEN': 'SHIN',
    'TAH': 'TA',
    'TCHEH': 'CHE',
    'TEH MARBUTA': 'TEHM',
    'TEH': 'TE',
    'THAL': 'ZAL',
    'THEH': 'SE',
    'WAW WITH HAMZA ABOVE': 'HMZV',
    'WAW': 'WAW',
    'YEH WITH HAMZA ABOVE': 'HMZY',
    'YEH': 'YEA',
    'FARSI YEH': 'YE',
    'ZAH': 'ZA',
    'ZAIN': 'ZE',
}

def parse_codepoints():
    codepoints = {}

    for number in string.digits:
        codepoints[str(number)] = number

    for codepoint in range(0x110000):
        ch = chr(codepoint)
        name = unicodedata.name(ch, '')

        # Ascii and non-ascii letters
        if (m := re.fullmatch(r'LATIN SMALL (LETTER|LIGATURE) (\w+)', name)):
            letter = m.group(2)
            if letter == 'THORN':
                letter = 'THRN'
            codepoints[letter] = ch

        if (m := re.fullmatch(r'LATIN (CAPITAL|SMALL) LETTER (\w) WITH (.*)', name)):
            capital = m.group(1) == 'CAPITAL'
            letter = m.group(2)
            accent = m.group(3)

            if accent not in ACCENT_TO_QMK:
                # print(accent)
                continue

            for acc in ACCENT_TO_QMK[accent]:
                if capital and len(acc) == 2:
                    codepoints['C' + letter + acc] = ch
                if not capital and len(acc) == 2:
                    codepoints['L' + letter + acc] = ch
                if not capital and len(acc) == 3:
                    codepoints[letter + acc] = ch

    codepoints['LMDT'] = 'ŀ' # Ambiguous
    codepoints.update(CODEPOINTS_SYMBOLS)
    return codepoints

def language_codepoints():
    codepoints = {}

    for codepoint in range(0x0370, 0x0400):
        ch = chr(codepoint)
        if (m := re.fullmatch(r'GREEK SMALL LETTER ((FINAL )?\w+)', unicodedata.name(ch, ''))):
            letter = m.group(1)
            codepoints[('greek', GREEK_ABBRVS.get(letter, letter))] = ch
    codepoints[('greek', 'DIAT')] = '΅'
    codepoints[('greek', 'TONS')] = '΄'

    for codepoint in range(0x0400, 0x0500):
        ch = chr(codepoint)
        if (m := re.fullmatch(r'CYRILLIC SMALL LETTER (\w+)', unicodedata.name(ch, ''))):
            codepoints[('russian_typewriter', m.group(1))] = ch
            codepoints[('russian', m.group(1))] = ch
            codepoints[('serbian', m.group(1))] = ch
            codepoints[('ukrainian', m.group(1))] = ch
    for sym, ch in CYRILLIC_EXTRA.items():
        codepoints[('russian_typewriter', sym)] = ch
        codepoints[('russian', sym)] = ch
        codepoints[('serbian', sym)] = ch
        codepoints[('ukrainian', sym)] = ch
    codepoints[('ukrainian', 'I')] = 'і'
    codepoints[('ukrainian', 'Y')] = 'и'
    codepoints[('ukrainian', 'E')] = 'е'

    for codepoint in range(0x0590, 0x0600):
        ch = chr(codepoint)
        if (m := re.fullmatch(r'HEBREW LETTER ((FINAL )?\w+)', unicodedata.name(ch, ''))):
            letter = m.group(1)
            codepoints[('hebrew', HEBREW_ABBRVS.get(letter, letter))] = ch

    for codepoint in range(0x0600, 0x06FF):
        ch = chr(codepoint)
        if (m := re.fullmatch(r'ARABIC LETTER (.*)', unicodedata.name(ch, ''))):
            letter = m.group(1)
            if letter in FARSI_NAMES:
                codepoints[('farsi', FARSI_NAMES[letter])] = ch
        if (m := re.fullmatch(r'EXTENDED ARABIC-INDIC DIGIT (\w+)', unicodedata.name(ch, ''))):
            number = NUMBERS.index(m.group(1))
            codepoints[('farsi', str(number) + 'A')] = ch
    codepoints[('farsi', 'QSA')] = '؟'
    codepoints[('farsi', 'SCLA')] = '؛'
    codepoints[('farsi', 'THS')] = '٬'
    codepoints[('farsi', 'DECS')] = '٬'
    codepoints[('farsi', 'RIAL')] = '﷼'
    codepoints[('farsi', 'PRCA')] = '٪'
    codepoints[('farsi', 'COMA')] = '،'
    codepoints[('farsi', 'TATW')] = 'ـ'
    codepoints[('farsi', 'SUK')] = 'ْ'
    codepoints[('farsi', 'DMTN')] = 'ٌ'
    codepoints[('farsi', 'KSTN')] = 'ٍ'
    codepoints[('farsi', 'FTHN')] = 'ً'
    codepoints[('farsi', 'DMM')] = 'ُ'
    codepoints[('farsi', 'KAS')] = 'ِ'
    codepoints[('farsi', 'FAT')] = 'َ'
    codepoints[('farsi', 'HMZA')] = '\u0654'
    codepoints[('farsi', 'SUPA')] = '◌ٰ'
    codepoints[('farsi', 'MADO')] = '◌ۤ'
    codepoints[('farsi', 'TSDD')] = '\u0651'

    codepoints[('turkish_f', 'I')] = 'ı' # Normal i has no dot
    codepoints[('turkish_q', 'I')] = 'ı' # Normal i has no dot
    codepoints[('turkish_q', 'IDOT')] = 'i' # Lowercase of idot is just i
    codepoints[('turkish_f', 'IDOT')] = 'i' # Lowercase of idot is just i

    return codepoints

def parse_qmk():
    codepoints = parse_codepoints()
    lang_codepoints = language_codepoints()
    qmk_results = {}
    for qmk_keymap in os.listdir(QMK_KEYMAPS):
        matches = re.fullmatch(r'keymap_(.*).h', qmk_keymap)
        if matches is None:
            continue

        with open(os.path.join(QMK_KEYMAPS, qmk_keymap)) as f:
            contents = f.read()
        layout_name = matches.group(1)
        qmk_results['qmk:' + layout_name] = {}

        if layout_name == 'neo2':
            continue # skip it
        if layout_name == 'japanese':
            continue # for our intents, the layout is equivalent to english. This is how ZMK handles it.

        for mapping in re.findall(r'#define +(.*?) +(.*?) +// (.*)', contents):
            qmk_name, os_keycode, char = mapping

            if 'ALGR(' in os_keycode:
                continue # Because ZMK doesn't account for ALGR keycodes, ignore them here
            if '(' in os_keycode:
                continue # Actually, ignore all modifiers

            os_keycode = QMK_ABBRVS.get(os_keycode, os_keycode)
            if os_keycode not in QMK_KEYCODES:
                print('SKIP', os_keycode)
                continue

            char = char.replace(' (dead)', '') # Nothing special for dead keys
            char = char.replace(' (Apple logo)', '') # Nothing special for apple logo
            if char == '(backslash)':
                char = '\\'

            codepoint = qmk_name[qmk_name.index('_')+1:]
            c_char = lang_codepoints.get((layout_name, codepoint), codepoints.get(codepoint))
            if c_char is not None:
                if c_char != char and c_char != char.lower():
                    print('WRONG', c_char, char, codepoint, qmk_name, layout_name)
                char = c_char
            else:
                print('NO MATCH', char, codepoint, qmk_name, layout_name)

            # if layout_name == 'icelandic' and codepoint == 'RNGA':


            if char in qmk_results['qmk:' + layout_name]:
                if os_keycode == 'KC_NUBS':
                    char += ' (NUBS)'
                elif qmk_name.endswith('_2'):
                    char += '_2'
                else:
                    print('DUPLICATE', char, layout_name)
                    # raise ValueError(f'Char {char} already in the mapping')
            qmk_results['qmk:' + layout_name][char] = os_keycode
    return qmk_results

def generate_layout_pattern(text_layout):
    layout_pattern = list(text_layout)
    codepoint_inv = { c: qmk for qmk,c in parse_codepoints().items() }
    codepoint_inv['@'] = 'NONUS_BACKSLASH'
    codepoint_inv['\\'] = 'BACKSLASH'
    codepoint_inv[','] = 'COMMA'
    for i, c in enumerate(layout_pattern):
        if c != ' ' and c in codepoint_inv:
            layout_pattern[i] = QMK_ABBRVS.get('KC_' + codepoint_inv[c], 'KC_' + codepoint_inv[c])
    return layout_pattern

if __name__ == '__main__':
    print(parse_codepoints())
    print(language_codepoints())

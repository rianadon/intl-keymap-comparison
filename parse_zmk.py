import os
import re
import yaml

ZMK_KEYMAPS = 'zmk-locales/include/locale'
CODEPOINTS = 'zmk-locale-generator/zmk_locale_generator/codepoints.yaml'

ZMK_TO_QMK = {
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_A)': 'KC_A',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_B)': 'KC_B',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_C)': 'KC_C',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_D)': 'KC_D',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_E)': 'KC_E',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_F)': 'KC_F',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_G)': 'KC_G',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_H)': 'KC_H',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_I)': 'KC_I',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_J)': 'KC_J',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_K)': 'KC_K',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_L)': 'KC_L',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_M)': 'KC_M',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_N)': 'KC_N',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_O)': 'KC_O',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_P)': 'KC_P',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_Q)': 'KC_Q',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_R)': 'KC_R',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_S)': 'KC_S',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_T)': 'KC_T',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_U)': 'KC_U',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_V)': 'KC_V',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_W)': 'KC_W',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_X)': 'KC_X',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_Y)': 'KC_Y',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_Z)': 'KC_Z',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_1_AND_EXCLAMATION)': 'KC_1',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_2_AND_AT)': 'KC_2',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_3_AND_HASH)': 'KC_3',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_4_AND_DOLLAR)': 'KC_4',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_5_AND_PERCENT)': 'KC_5',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_6_AND_CARET)': 'KC_6',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_7_AND_AMPERSAND)': 'KC_7',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_8_AND_ASTERISK)': 'KC_8',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_9_AND_LEFT_PARENTHESIS)': 'KC_9',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_0_AND_RIGHT_PARENTHESIS)': 'KC_0',

    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_SPACEBAR)': 'KC_SPACE',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_MINUS_AND_UNDERSCORE)': 'KC_MINUS',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_EQUAL_AND_PLUS)': 'KC_EQUAL',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_LEFT_BRACKET_AND_LEFT_BRACE)': 'KC_LEFT_BRACKET',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_RIGHT_BRACKET_AND_RIGHT_BRACE)': 'KC_RIGHT_BRACKET',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_BACKSLASH_AND_PIPE)': 'KC_BACKSLASH',

    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_SEMICOLON_AND_COLON)': 'KC_SEMICOLON',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_APOSTROPHE_AND_QUOTE)': 'KC_QUOTE',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_GRAVE_ACCENT_AND_TILDE)': 'KC_GRAVE',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_COMMA_AND_LESS_THAN)': 'KC_COMMA',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_PERIOD_AND_GREATER_THAN)': 'KC_DOT',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_SLASH_AND_QUESTION_MARK)': 'KC_SLASH',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_NON_US_BACKSLASH_AND_PIPE)': 'KC_NONUS_BACKSLASH',

    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_INTERNATIONAL1)': 'KC_INTERNATIONAL_1',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_INTERNATIONAL2)': 'KC_INTERNATIONAL_2',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_INTERNATIONAL3)': 'KC_INTERNATIONAL_3',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_INTERNATIONAL4)': 'KC_INTERNATIONAL_4',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_INTERNATIONAL5)': 'KC_INTERNATIONAL_5',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_INTERNATIONAL6)': 'KC_INTERNATIONAL_6',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_INTERNATIONAL7)': 'KC_INTERNATIONAL_7',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_INTERNATIONAL8)': 'KC_INTERNATIONAL_8',
    'ZMK_HID_USAGE(HID_USAGE_KEY, HID_USAGE_KEY_KEYBOARD_INTERNATIONAL9)': 'KC_INTERNATIONAL_9',
}

ZMK_MODIFIER_TO_QMK = {
    'LS': 'LSFT',
    'LC': 'LCTL',
    'RS': 'RSFT',
    'RC': 'RCTL',
    'LA': 'LALT',
    'RA': 'RALT',
}

def parse_codepoints():
    inv_mapping = {}
    with open(CODEPOINTS, encoding="utf-8") as f:
        contents = yaml.load(f, Loader=yaml.CLoader)
        for lis in contents:
            for key, val in lis.items():
                if type(val) == list:
                    for v in val:
                        inv_mapping[v] = key
                else:
                    inv_mapping[val] = key

    return inv_mapping

def parse_os_keycode(keycode):
    if (m := re.fullmatch(r'(\w+)\((.*)\)', keycode)):
        modifier = m.group(1)
        if modifier == 'ZMK_HID_USAGE':
            if keycode in ZMK_TO_QMK:
                return ZMK_TO_QMK[keycode]
            raise ValueError('Unknown keycode ' + keycode)
        if modifier in ZMK_MODIFIER_TO_QMK:
            return ZMK_MODIFIER_TO_QMK[modifier] + '(' + parse_os_keycode(m.group(2)) + ')'
        raise ValueError('Unknown modifier ' + modifier)
    raise ValueError('Unrecognized keycode format ' + keycode)

def parse_zmk():
    codepoints = parse_codepoints()

    zmk_results = {}
    for zmk_keymap in os.listdir(ZMK_KEYMAPS):
        matches = re.fullmatch(r'keys_(.*).h', zmk_keymap)
        if matches is None:
            continue

        with open(os.path.join(ZMK_KEYMAPS, zmk_keymap)) as f:
            contents = f.read()
        layout_name = matches.group(1)
        zmk_results['zmk:' + layout_name] = {}

        defined = set()
        for mapping in re.findall(r'#define +(.*?) +(.*?)$', contents, re.M):
            zmk_name, os_keycode = mapping
            codepoint = zmk_name[zmk_name.index('_')+1:]
            if not os_keycode.startswith('(') and os_keycode.endswith(')'):
                raise ValueErorr('Wrong formatting for OS keycode')
            os_keycode = os_keycode[1:-1]

            if os_keycode in defined:
                continue # Ignore aliases
            defined.add(zmk_name)

            if 'S(' in os_keycode or 'C(' in os_keycode or 'A(' in os_keycode:
                continue # Ignore modifiers
            if 'HID_USAGE_KEY_KEYBOARD_SPACEBAR' in os_keycode:
                continue # Ignore space

            if 'NON_US_BACKSLASH_AND_PIPE' in os_keycode and any(layout_name.startswith(p) for p in ['el', 'uk']):
                continue # Ignore extra ISO key on Greek layouts for QMK compatibility

            if not layout_name.startswith('el') and codepoint == 'MU':
                codepoint = 'MICRO' # MU is only for Greek! Stupid ZMK

            char = codepoints[codepoint]
            zmk_results['zmk:' + layout_name][char] = parse_os_keycode(os_keycode)
    return zmk_results

"""Chapter 9, episode 9.3 (Dalton, Essays II and III, Memoirs of the Manchester Society vol. 5 part 2, printed 1802):
the table of the force of vapour and the rules on pp. 536 to 594. Run from ROOT:
    python -X utf8 -I code/ch09/ep93_numbers.py          (add -v to list every printed-against-computed flag)
Standalone: inline data (the 330 printed rows of pp. 559 to 563, the 66 rows of pp. 585 to 587), Fractions and SymPy only.
Last line: PASS.
Precision rule of the chapter: a bound comes from the half unit of EVERY printed input of a number (each at the last printed
digit), by corners(); never from the digits of the result. A range over a premise is a sensitivity and is never called a bound.
A flag is a difference of a print from a computed value that exceeds a stated tolerance; a flag is not a bound.
Sections:
 1  the table of the force of vapour, 330 rows, 17 flags of the rule
 2  Essay II (pp. 550 to 574): 8 flags; the equal-distance rule; the space of the air p/(p - f)
 3  Essay III (pp. 574 to 594): the table of 66 rows, 41 flags; the tail, 0 flags
 4  comparison with chapter 4 (Robison, Watt, Southern): 24 flags
 5  bounds from all printed inputs of each comparison (corners of the half units)
 6  the totals: 17 + 8 + 41 + 0 + 24 = 90 flags (the other 13 flags of the chapter total of 103 belong to 9.5 and 9.6)"""
import itertools
import math
import sys
from fractions import Fraction as F
import sympy as sp

N_CHECKS = 0
NOTES = []
FAILS = []
OUT = []
VERBOSE = "-v" in sys.argv
FLAGS = {}


def chk(label, got, want, tol=0):
    """exact (tol = 0) or tolerance check"""
    global N_CHECKS
    N_CHECKS += 1
    if isinstance(got, (tuple, list)) or isinstance(want, (tuple, list)):
        try:
            ok = len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want))
        except (TypeError, ValueError):
            ok = list(got) == list(want)
        if not ok:
            FAILS.append(label)
            print("FAIL", label, "got", list(got), "want", list(want))
        return
    ok = abs(F(got) - F(want)) <= F(tol)
    if not ok:
        FAILS.append(label)
        print("FAIL", label, "got", float(F(got)), "want", float(F(want)))


def truth(label, cond):
    global N_CHECKS
    N_CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def flag(sec, msg):
    FLAGS.setdefault(sec, []).append(msg)
    if VERBOSE:
        print("FLAG", sec, msg)


def nflags(label, sec, want):
    global N_CHECKS
    N_CHECKS += 1
    got = len(FLAGS.get(sec, []))
    if got != want:
        FAILS.append(label)
        print("FAIL flags", label, "got", got, "want", want)


def decimals(s):
    s = str(s)
    return len(s.split(".")[1]) if "." in s else 0


def prec(label, printed, computed, expect, data=None, hu=None):
    """printed: the number as printed (decimal string); computed: from the printed data; expect: the flags that must hold,
    made of H (inside the half unit of the printed digits), U (inside one unit, outside the half unit), D (inside the data bound)"""
    global N_CHECKS
    N_CHECKS += 1
    p = F(printed)
    hu = F(hu) if hu is not None else F(1, 2) * F(1, 10 ** decimals(printed))
    d = F(computed) - p
    got = ""
    if abs(d) <= hu:
        got += "H"
    elif abs(d) <= 2 * hu:
        got += "U"
    if data is not None and abs(d) <= F(data):
        got += "D"
    if got != expect:
        FAILS.append(label)
        print("FAIL prec", label, "flags", repr(got), "expected", repr(expect), "diff", float(d))
    NOTES.append((label, str(printed), float(computed), float(d), got))
    return d


def corners(fn, centers, halves):
    """worst-case range of fn over the corners of the half-unit box of ALL its printed inputs (a data bound)"""
    vals = []
    for s in itertools.product([-1, 1], repeat=len(centers)):
        vals.append(fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]))
    return min(vals), max(vals)


def report(label, lo, hi, centre):
    """record a data bound with its centre; the text of the episode quotes these lines"""
    OUT.append("%s: centre %.4f, bound %.4f to %.4f" % (label, float(centre), float(lo), float(hi)))


# ------------------------------------------------------------------ the printed table of the force of vapour, pp. 559 to 563
# Strings as printed (',013' = 0.013; '1. 07' = 1.07; a comma stands for a printed point in the 1802 print). Degrees F, inches of mercury.
Fraction = F

def parse(s):
    s = s.replace(' ', '').replace(',', '.')
    if s.startswith('.'):
        s = '0' + s
    return Fraction(s)

# page 559 (leaf 24): columns -40..14 | 15..33 | 34..53
P559 = {
    -40: ',013', -30: ',020', -20: ',030', -10: ',043',
    0: ',064', 1: ',066', 2: ',068', 3: ',071', 4: ',074', 5: ',076', 6: ',079', 7: ',082', 8: ',085', 9: ',087',
    10: ',090', 11: ',093', 12: ',096', 13: ',100', 14: ',104',
    15: ',108', 16: ',112', 17: ',116', 18: ',120', 19: ',124', 20: ',129', 21: ',134', 22: ',139', 23: ',144',
    24: ',150', 25: ',156', 26: ',162', 27: ',168', 28: ',174', 29: ',180', 30: ',186', 31: ',193',
    32: ',200', 33: ',207',
    34: ',214', 35: ',221', 36: ',229', 37: ',237', 38: ',245', 39: ',254', 40: ',263', 41: ',273', 42: ',283',
    43: ',294', 44: ',305', 45: ',316', 46: ',328', 47: ',339', 48: ',351', 49: ',363', 50: ',375', 51: ',388',
    52: ',401', 53: ',415',
}
# page 560 (leaf 25): columns 54..81 | 82..109 | 110..137
P560 = {
    54: ',429', 55: ',443', 56: ',458', 57: ',474', 58: ',490', 59: ',507', 60: ',524', 61: ',542', 62: ',560',
    63: ',578', 64: ',597', 65: ',616', 66: ',635', 67: ',655', 68: ',676', 69: ',698', 70: ',721', 71: ',745',
    72: ',770', 73: ',796', 74: ',823', 75: ',851', 76: ',880', 77: ',910', 78: ',940', 79: ',971', 80: '1. 00',
    81: '1. 04',
    82: '1. 07', 83: '1. 10', 84: '1. 14', 85: '1. 17', 86: '1. 21', 87: '1. 24', 88: '1. 28', 89: '1. 32',
    90: '1. 36', 91: '1. 40', 92: '1. 44', 93: '1. 48', 94: '1. 53', 95: '1. 58', 96: '1. 63', 97: '1. 68',
    98: '1. 74', 99: '1. 80', 100: '1. 86', 101: '1. 92', 102: '1. 98', 103: '2. 04', 104: '2. 11', 105: '2. 18',
    106: '2. 25', 107: '2. 32', 108: '2. 39', 109: '2. 46',
    110: '2. 53', 111: '2. 60', 112: '2. 68', 113: '2. 76', 114: '2. 84', 115: '2. 92', 116: '3, 00', 117: '3. 08',
    118: '3. 16', 119: '3. 25', 120: '3. 33', 121: '3. 42', 122: '3. 50', 123: '3. 59', 124: '3. 69', 125: '3. 79',
    126: '3. 89', 127: '4. 00', 128: '4. 11', 129: '4. 22', 130: '4. 34', 131: '4. 47', 132: '4. 60', 133: '4. 73',
    134: '4. 86', 135: '5. 00', 136: '5. 14', 137: '5. 29',
}

# page 561 (leaf 26): columns 138..165 | 166..193 | 194..220 (a printed rule between 212 and 213)
P561 = {
    138: '5. 44', 139: '5. 59', 140: '5. 74', 141: '5. 90', 142: '6. 05', 143: '6. 21', 144: '6. 37', 145: '6. 53',
    146: '6. 70', 147: '6. 87', 148: '7. 05', 149: '7. 23', 150: '7. 42', 151: '7. 61', 152: '7. 81', 153: '8. 01',
    154: '8, 20', 155: '8. 40', 156: '8. 60', 157: '8. 81', 158: '9. 02', 159: '9. 24', 160: '9. 46', 161: '9. 68',
    162: '9. 91', 163: '10. 15', 164: '10. 41', 165: '10. 68',
    166: '10. 96', 167: '11. 25', 168: '11. 54', 169: '11. 83', 170: '12. 13', 171: '12. 43', 172: '12. 73',
    173: '13. 02', 174: '13. 32', 175: '13. 62', 176: '13. 92', 177: '14. 22', 178: '14. 52', 179: '14. 83',
    180: '15. 15', 181: '15. 50', 182: '15. 86', 183: '16. 23', 184: '16. 61', 185: '17. 00', 186: '17. 40',
    187: '17. 80', 188: '18. 20', 189: '18. 60', 190: '19. 00', 191: '19. 42', 192: '19. 86', 193: '20. 32',
    194: '20. 77', 195: '21. 22', 196: '21. 68', 197: '22. 13', 198: '22. 69', 199: '23. 16', 200: '23, 64',
    201: '24. 12', 202: '24. 61', 203: '25. 10', 204: '25. 61', 205: '26. 13', 206: '26. 66', 207: '27. 20',
    208: '27. 74', 209: '28. 29', 210: '28. 84', 211: '29. 41', 212: '30. 00',
    213: '30. 60', 214: '31. 21', 215: '31. 83', 216: '32. 46', 217: '33. 09', 218: '33. 72', 219: '34. 35',
    220: '34. 99',
}
# page 562 (leaf 27): columns 221..248 | 249..276 | 277..304
P562 = {
    221: '35. 63', 222: '36. 25', 223: '36. 88', 224: '37. 53', 225: '38. 20', 226: '38. 89', 227: '39. 59',
    228: '40. 30', 229: '41. 02', 230: '41. 75', 231: '42. 49', 232: '43. 24', 233: '44. 00', 234: '44. 78',
    235: '45. 58', 236: '46. 39', 237: '47. 20', 238: '48. 02', 239: '48. 84', 240: '49. 67', 241: '50. 50',
    242: '51. 34', 243: '52. 18', 244: '53. 03', 245: '53. 88', 246: '54. 68', 247: '55. 54', 248: '56. 42',
    249: '57. 31', 250: '58. 21', 251: '59. 12', 252: '60. 05', 253: '61. 00', 254: '61. 92', 255: '62. 85',
    256: '63. 76', 257: '64. 82', 258: '65. 78', 259: '66. 75', 260: '67. 73', 261: '68. 72', 262: '69. 72',
    263: '70. 73', 264: '71. 74', 265: '72. 76', 266: '73. 77', 267: '74. 79', 268: '75. 80', 269: '76. 82',
    270: '77. 85', 271: '78. 89', 272: '79. 94', 273: '80. 98', 274: '82. 01', 275: '83. 13', 276: '84. 35',
    277: '85. 47', 278: '86. 50', 279: '87. 63', 280: '88. 75', 281: '89. 87', 282: '90. 99', 283: '92. 11',
    284: '93. 23', 285: '94. 35', 286: '95. 48', 287: '96. 64', 288: '97. 80', 289: '98. 96', 290: '100. 12',
    291: '101. 28', 292: '102. 45', 293: '103. 63', 294: '104. 80', 295: '105. 97', 296: '107. 14',
    297: '108. 31', 298: '109. 48', 299: '110. 64', 300: '111. 81', 301: '112. 98', 302: '114. 15',
    303: '115. 32', 304: '116. 50',
}
# page 563 (leaf 28): columns 305..311 | 312..318 | 319..325
P563 = {
    305: '117. 68', 306: '118. 86', 307: '120. 03', 308: '121. 20', 309: '122, 37', 310: '123. 53', 311: '124. 69',
    312: '125. 85', 313: '127. 00', 314: '128. 15', 315: '129. 29', 316: '130. 43', 317: '131. 57', 318: '132. 72',
    319: '133. 86', 320: '135. 00', 321: '136. 14', 322: '137. 28', 323: '138. 42', 324: '139. 56', 325: '140. 70',
}
TABLE = {}
for _d in (P559, P560, P561, P562, P563):
    for _k, _v in _d.items():
        TABLE[_k] = parse(_v)



T = TABLE


def tab(t):
    """Dalton's table at a (possibly fractional) temperature by linear interpolation between one-degree rows."""
    t = F(t)
    lo = int(t // 1)
    if t == lo:
        return T[lo]
    return T[lo] + (t - lo) * (T[lo + 1] - T[lo])


def p3(s):
    s = s.replace(' ', '').replace(',', '.')
    if s.startswith('.'):
        s = '0' + s
    return F(s)


# Essay III table of the full evaporating force, pp. 585 to 587 (rows 20 to 85 F)
ROWS3 = {
 20: ('.129', '.52', '.67', '.82'), 21: ('.134', '.54', '.69', '.85'), 22: ('.139', '.56', '.71', '.88'),
 23: ('.144', '.58', '.73', '.91'), 24: ('.150', '.60', '.77', '.94'), 25: ('.156', '.62', '.79', '.97'),
 26: ('.162', '.65', '.82', '1. 02'), 27: ('.168', '.67', '.86', '1. 05'),
 28: (None, '.70', '.90', '1. 10'),
 29: ('.180', '.72', '.93', '1. 13'), 30: ('.186', '.74', '.95', '1. 17'), 31: ('.193', '.77', '.99', '1. 21'),
 32: ('.200', '.80', '1. 03', '1. 26'), 33: ('.207', '.83', '1. 07', '1. 30'),
 34: ('.214', '.86', '1. 11', '1. 35'), 35: ('.221', '.80', '1. 14', '1. 39'), 36: ('.229', '.92', '1. 18', '1. 45'),
 37: ('.237', '.95', '1. 22', '1. 49'), 38: ('.245', '.98', '1. 26', '1. 54'), 39: ('.254', '1. 02', '1. 31', '1. 60'),
 40: ('.263', '1. 05', '1. 35', '1. 65'), 41: ('.273', '1. 09', '1. 40', '1. 71'), 42: ('.283', '1. 13', '1. 45', '1. 78'),
 43: ('.294', '1. 18', '1. 51', '1. 85'), 44: ('.305', '1. 22', '1. 57', '1. 92'), 45: ('.316', '1. 26', '1. 62', '1. 99'),
 46: ('.327', '1. 31', '1. 68', '2. 06'), 47: ('.339', '1. 36', '1. 75', '2. 13'), 48: ('.351', '1. 40', '1. 80', '2. 20'),
 49: ('.363', '1. 45', '1. 86', '2. 28'), 50: ('.375', '1. 50', '1. 92', '2. 36'), 51: ('.388', '1. 55', '1. 99', '2. 44'),
 52: ('.401', '1. 60', '2. 06', '2. 51'), 53: ('.415', '1. 66', '2. 13', '2. 61'), 54: ('.429', '1. 71', '2. 20', '2. 69'),
 55: ('.443', '1. 77', '2. 28', '2. 78'), 56: ('.458', '1. 83', '2. 35', '2. 88'), 57: ('.474', '1. 90', '2. 43', '2. 98'),
 58: ('.490', '1. 96', '2. 52', '3. 08'), 59: ('.507', '2. 03', '2. 61', '3. 19'), 60: ('.524', '2. 10', '2. 70', '3. 30'),
 61: ('.542', '2. 17', '2. 79', '3. 41'),
 62: ('.560', '2. 24', '2. 88', '3. 52'), 63: ('.578', '2. 31', '2. 97', '3. 63'), 64: ('.597', '2. 39', '3. 07', '3. 76'),
 65: ('.616', '2. 46', '3. 16', '3. 87'), 66: ('.635', '2. 54', '3. 27', '3. 99'), 67: ('.655', '2. 62', '3. 37', '4. 12'),
 68: ('.676', '2. 70', '3. 47', '4. 24'), 69: ('.698', '2. 79', '3. 59', '4. 38'), 70: ('.721', '2. 88', '3. 70', '4. 53'),
 71: ('.745', '2. 98', '3. 83', '4. 68'), 72: ('.770', '3. 08', '3. 96', '4. 84'), 73: ('.796', '3. 18', '4. 09', '5. 00'),
 74: ('.823', '3. 29', '4. 23', '5. 17'), 75: ('.851', '3. 40', '4. 37', '5. 34'), 76: ('.880', '3. 52', '4. 52', '5. 53'),
 77: ('.910', '3. 65', '4. 68', '5. 72'), 78: ('.940', '3. 76', '4. 83', '5. 91'), 79: ('.971', '3. 88', '4. 99', '6. 10'),
 80: ('1. 00', '4. 00', '5. 14', '6. 29'), 81: ('1. 04', '4. 16', '5. 35', '6. 54'), 82: ('1. 07', '4. 28', '5. 50', '6. 73'),
 83: ('1. 10', '4. 40', '5. 66', '6. 91'), 84: ('1. 14', '4. 56', '5. 86', '7. 17'), 85: ('1. 17', '4. 68', '6. 07', '7. 46'),
}

# Robison (1822 edition, p. 29), Watt Tables I and IV, Southern: numbers of the chapter 4 report, inches of mercury
ROBISON = {32: F(0), 40: F(1, 10), 50: F(2, 10), 60: F(35, 100), 70: F(55, 100), 80: F(82, 100), 90: F(118, 100), 100: F(16, 10),
           110: F(225, 100), 120: F(3), 130: F(395, 100), 140: F(515, 100), 150: F(672, 100), 160: F(865, 100), 170: F(1105, 100),
           180: F(1405, 100), 190: F(1785, 100), 200: F(2262, 100), 210: F(2865, 100), 220: F(358, 10), 230: F(445, 10), 240: F(549, 10),
           250: F(668, 10), 260: F(803, 10), 270: F(941, 10), 280: F(1059, 10)}
WATT_I = {55: F(15, 100), 74: F(65, 100), 81: F(80, 100), 95: F(130, 100), 104: F(175, 100), 118: F(268, 100), 128: F(360, 100),
          135: F(453, 100), 142: F(546, 100), 148: F(640, 100), 153: F(7325, 1000), 157: F(825, 100), 161: F(918, 100), 164: F(1010, 100),
          167: F(1107, 100), 172: F(1195, 100), 175: F(1288, 100), 180: F(1473, 100), 185: F(1658, 100), 189: F(1845, 100)}
WATT_IV = {213: 30, 215: 31, 217: 32, 219: 33, 222: 35, 225: 37, F(459, 2): 40, 234: 43, 240: 49, F(489, 2): 52, F(501, 2): 58, 257: 64,
           F(525, 2): 70, 268: 76, F(545, 2): 82}
SOUTHERN_PTS = {212: F(298, 10), F(2503, 10): F(596, 10), F(2934, 10): F(1192, 10), F(3436, 10): F(2384, 10)}


def southern(t):
    """Southern's printed formula (chapter 4): T = t + 52, E = e - 1/10, T^5.14 / m = E, m = 9.425e10."""
    return (float(t) + 52) ** 5.14 / 9.425e10 + 0.1


def s1_table():
    """the table of pp. 559 to 563 (print of 1802): 17 flags (the rule of the table)"""
    S = "table_rule"
    keys = sorted(T)
    exp = [-40, -30, -20, -10] + list(range(0, 326))
    truth("the table has 330 rows: -40, -30, -20, -10 and every degree 0 to 325", keys == exp and len(keys) == 330)
    chk("T(32) = 0.200", T[32], F(1, 5))
    chk("T(212) = 30", T[212], 30)
    d1 = {k: T[k + 1] - T[k] for k in range(0, 325)}
    d2 = {k: d1[k + 1] - d1[k] for k in range(0, 324)}
    for k in sorted(d2):
        if d2[k] > F(5, 100) or d2[k] < F(-1, 100):
            flag(S, "second difference at %d: %s" % (k, float(d2[k])))
    truth("the table increases at every degree 0 to 325", all(T[k + 1] > T[k] for k in range(0, 325)))
    pts = [(F(32) + F(45, 4) * n) for n in range(17)]
    printed17 = [F(200, 1000), F(297, 1000), F(435, 1000), F(630, 1000), F(910, 1000), F(1290, 1000), F(1820, 1000),
                 F(2540, 1000), F(3500, 1000), F(4760, 1000), F(6450, 1000), F(8550, 1000), F(11250, 1000),
                 F(14600, 1000), F(18800, 1000), F(24000, 1000), F(30000, 1000)]
    printed_ratios17 = [F(1485, 1000), F(1465, 1000), F(145, 100), F(144, 100), F(143, 100), F(141, 100), F(140, 100),
                        F(138, 100), F(136, 100), F(135, 100), F(133, 100), F(132, 100), F(130, 100), F(129, 100),
                        F(127, 100), F(125, 100)]
    for t, p in zip(pts, printed17):
        v = tab(t)
        if abs(v - p) > F(5, 1000) + p * F(1, 200):
            flag(S, "p. 557 row %s: printed %s, table interpolated %s" % (float(t), float(p), float(v)))
    for i in range(16):
        r = printed17[i + 1] / printed17[i]
        if not abs(r - printed_ratios17[i]) <= F(6, 1000):
            flag(S, "ratio %d printed %s computed %s" % (i, float(printed_ratios17[i]), float(r)))
    div1_t = [32, 77, 122, 167, 212]
    div1_f = [F(2, 10), F(91, 100), F(35, 10), F(1125, 100), F(30)]
    div1_r = [F(455, 100), F(3846, 1000), F(3214, 1000), F(2666, 1000)]
    for i in range(4):
        r = div1_f[i + 1] / div1_f[i]
        if abs(r - div1_r[i]) > F(1, 1000):
            flag(S, "p. 556 first division %d to %d: printed %s computed %.4f" % (div1_t[i], div1_t[i + 1], float(div1_r[i]), float(r)))
    div2_f = [F(2, 10), F(435, 1000), F(91, 100), F(182, 100), F(35, 10), F(645, 100), F(1125, 100), F(188, 10), F(30)]
    div2_r = [F(217, 100), F(209, 100), F(200, 100), F(192, 100), F(184, 100), F(175, 100), F(167, 100), F(159, 100)]
    for i in range(8):
        r = div2_f[i + 1] / div2_f[i]
        if abs(r - div2_r[i]) > F(7, 1000):
            flag(S, "p. 556 second division row %d printed %s computed %.4f" % (i, float(div2_r[i]), float(r)))
    below = [F(1500, 1000), F(1515, 1000), F(1530, 1000), F(1545, 1000)]
    f = F(2, 10)
    t = F(32)
    for r in below:
        f = f / r
        t = t - F(45, 4)
        if t >= 0 and abs(tab(t) - f) > F(3, 1000):
            flag(S, "below 32, t=%s: rule %.4f, table %.4f" % (float(t), float(f), float(tab(t))))

    def loginterp(tt):
        ks = [-40, -30, -20, -10, 0]
        for a, b in zip(ks, ks[1:]):
            if a <= tt <= b:
                fa, fb = float(T[a]), float(T[b])
                return math.exp(math.log(fa) + (tt - a) / (b - a) * (math.log(fb) - math.log(fa)))
        return None
    f = F(2, 10)
    t = F(32)
    for r in below:
        f = f / r
        t = t - F(45, 4)
        if t < 0 and abs(loginterp(float(t)) - float(f)) > 0.004:
            flag(S, "below 0, t=%s: rule %.4f, table %.4f" % (float(t), float(f), loginterp(float(t))))
    above = [F(1235, 1000), F(1220, 1000), F(1205, 1000), F(1190, 1000), F(1175, 1000), F(1160, 1000), F(1145, 1000), F(1130, 1000)]
    f = F(30)
    t = F(212)
    for r in above:
        f = f * r
        t = t + F(45, 4)
        tb = tab(t) if t <= 325 else None
        if tb is not None and abs(tb - f) > F(3, 100) * f / 10 + F(5, 100):
            flag(S, "above 212, t=%s: rule %.3f, table %.3f" % (float(t), float(f), float(tb)))
    if abs(T[212] / T[32] - 150) > 1:
        flag(S, "1:150")
    nflags("table of the force of vapour: 17 flags (the rule of the table)", S, 17)
    # tight numbers of the table used in the text
    chk("force 212 / force 32 = 150 (p. 551: as 1 : 150 nearly)", T[212] / T[32], 150)
    chk("printed range -40 to 325 = 365 degrees", 325 - (-40), 365)
    chk("measured range 32 to 212 = 180 degrees; 365/180 = 73/36", F(365, 180), F(73, 36))
    chk("the rows beyond the measured range: 365 - 180 = 185 degrees", 365 - 180, 185)
    chk("the 17 rows are 11 1/4 degrees apart: 16 x 11 1/4 = 180", 16 * F(45, 4), 180)
    chk("T(60) = 0.524 (p. 537: nearly 1/2 inch)", T[60], F("0.524"))
    chk("T(182) = 15.86 against half of 30", T[182], F("15.86"))
    chk("T(252) = 60.05 against double of 30", T[252], F("60.05"))
    chk("T(325) = 140.70", T[325], F("140.70"))
    # the first division (p. 556): ratios 2.1, ... the ratio of successive rows of 11 1/4 degrees falls by 0.01 to 0.02
    chk("geometric ratios of the printed 17 rows: 1.485 first, 1.25 last", (printed_ratios17[0], printed_ratios17[-1]) == (F(1485, 1000), F(125, 100)), True)


def s2_essay2():
    """Essay II (pp. 550 to 574): 8 flags (Essay II)"""
    S = "essay2"
    if abs(tab(182) - 15) > F(5, 10):
        flag(S, "p. 536: half force at 182 -> table gives %s" % float(tab(182)))
    if abs(tab(252) - 60) > F(5, 10):
        flag(S, "p. 537: double force at 252 -> table gives %s" % float(tab(252)))
    f_ether_62 = F(2975, 100) - F(1700, 100)
    chk("ether at 62 F: 29.75 - 17.00 = 12.75", f_ether_62, F(1275, 100))
    if f_ether_62 != F(1275, 100):
        flag(S, "ether 62")
    if abs(T[172] - f_ether_62) > F(1, 100):
        flag(S, "ether 62 F vs aqueous 172: %s vs %s" % (float(f_ether_62), float(T[172])))
    f_ether_147 = 35 + F(2975, 100)
    chk("ether at 147 F: 35 + 29.75 = 64.75", f_ether_147, F(6475, 100))
    if abs(T[257] - f_ether_147) > F(1, 100):
        flag(S, "ether 147 F vs aqueous 257: printed 64.75, table %s" % float(T[257]))
    f_air = F(295, 10) * F(825, 100) / 2
    chk("ether at 212 F: 29.5 x 8.25 / 2 = 121.6875", f_air, F(1216875, 10000))
    if f_air != F(12167, 100):
        flag(S, "p. 567 proportion: printed 121.67, computed %s" % float(f_air))
    if f_air + 16 != F(13767, 100):
        flag(S, "p. 567 whole force: printed 137.67, computed %s" % float(f_air + 16))
    if T[322] != F(13728, 100):
        flag(S, "table at 322 is %s not 137.28" % float(T[322]))
    chk("ether at 212 minus table at 322: 137.67 - 137.28 = 0.39", F(13767, 100) - T[322], F(39, 100))
    pc = (F(13767, 100) - T[322]) / T[322] * 100
    prec("ether against water at the equal distance: 0.3 per cent", "0.3", pc, "H")
    if abs(T[142] - 6) > F(1, 2):
        flag(S, "ether at 32: about 6 inches; table at 142 = %s" % float(T[142]))
    t_eq = 249
    sp_pc = (F(117, 2) - T[t_eq]) / T[t_eq] * 100
    chk("spirit: 58.5 minus the table at 249 (57.31) = 1.19", F(117, 2) - T[t_eq], F("1.19"))
    prec("spirit against water at the equal distance: 2.1 per cent", "2.1", sp_pc, "H")
    if F(117, 2) <= T[t_eq]:
        flag(S, "spirit: 58.5 does not exceed table at 249")
    chk("ether 212 - 102 = 110 and 212 + 110 = 322", (212 - 102, 212 + (212 - 102)) == (110, 322), True)
    chk("spirit boiling 175: equal distance 212 + 37 = 249", 212 + (212 - 175), 249)
    # ammonia (p. 569): depression 4.3 at 60 F; boiling near 140: water at 60 + 72 = 132
    chk("ammonia: the table at 132 F (60 + 72) is 4.60 against the printed depression 4.3", T[132], F("4.60"))
    chk("ammonia: 4.60 - 4.3 = 0.30 (not flagged by the script)", T[132] - F("4.3"), F("0.30"))
    # muriate of lime (p. 569): forces of aqueous vapour 18 degrees below the temperatures
    for t, pr in ((55, F(22, 100)), (65, F(30, 100)), (70, F(40, 100)), (95, F(90, 100))):
        v = T[t - 18]
        if abs(pr - v) > F(1, 100):
            flag(S, "muriate of lime at %d: printed %s, table at %d = %s" % (t, float(pr), t - 18, float(v)))
    # mercury and sulphuric acid (p. 570)
    chk("force .1 first at 13 F; 660 - 200 = 460 and 590 - 200 = 390 (printed)", (min(t for t in T if t >= 0 and T[t] >= F(1, 10)), 660 - 200, 590 - 200) == (13, 460, 390), True)
    # Roy (p. 570): .5969 and .5651 less .5117
    chk("Roy .5969 - .5117 = .0852", F(5969, 10000) - F(5117, 10000), F(852, 10000))
    chk("Roy .5651 - .5117 = .0534", F(5651, 10000) - F(5117, 10000), F(534, 10000))
    # Section II (pp. 571 to 573): the space of the air p/(p - f)
    def space(p, f):
        return F(p) / (F(p) - F(f))
    chk("p/(p-f), p = 30, f = 15: space 2", space(30, 15), 2)
    chk("p/(p-f), p = 30, f = 25: space 6", space(30, 25), 6)
    chk("p/(p-f), p = 60, f = 30: space 2", space(60, 30), 2)
    chk("1 + f/(p-f) = p/(p-f) for p = 30, f = 15", 1 + F(15) / (30 - 15), space(30, 15))
    if space(30, 15) != 2 or space(30, 25) != 6 or space(60, 30) != 2:
        flag(S, "p/(p-f) examples")
    if abs(space(30, T[203]) - 6) > F(1, 10):
        flag(S, "203 F: space with table force = %s, printed 6" % float(space(30, T[203])))
    pp, ff = sp.symbols("p f", positive=True)
    truth("SymPy: 1 + f/(p - f) = p/(p - f)", sp.simplify(1 + ff / (pp - ff) - pp / (pp - ff)) == 0)
    chk("table force at 203 F = 25.10; space 30/4.90 = 6.1224", F(round(float(space(30, T[203])), 4)).limit_denominator(10000), F("6.1224"))
    nflags("Essay II: 8 flags (Essay II)", S, 8)


def s3_essay3():
    """Essay III table (pp. 585 to 587): 41 flags; the tail: 0 flags (Essay III table, Essay III tail)"""
    S = "essay3_table"
    truth("Essay III table has 66 rows, 20 to 85 F", sorted(ROWS3) == list(range(20, 86)))
    n_force_diff = 0
    for t, (f, a, b, c) in sorted(ROWS3.items()):
        if f is None:
            continue
        if p3(f) != T[t]:
            n_force_diff += 1
            flag(S, "force at %d: pp. 585-587 print %s, pp. 559-560 print %s" % (t, f, float(T[t])))
    chk("force column rows that differ from the main table: 1", n_force_diff, 1)
    scales_24_7 = (F(24, 7) * 35, F(24, 7) * 45, F(24, 7) * 55)
    chk("scale 1 = 120", scales_24_7[0], 120)
    chk("scale 2 = 1080/7 = 154.29", scales_24_7[1], F(1080, 7))
    chk("scale 3 = 1320/7 = 188.57", scales_24_7[2], F(1320, 7))
    nc = [0, 0, 0]
    maxd = [F(0), F(0), F(0)]
    for t, (f, a, b, c) in sorted(ROWS3.items()):
        force = T[t]
        for k, (printed, sc) in enumerate(((a, scales_24_7[0]), (b, scales_24_7[1]), (c, scales_24_7[2]))):
            calc = force * sc / 30
            d = abs(p3(printed) - calc)
            if d > F(6, 1000):
                nc[k] += 1
                flag(S, "t=%d col %d printed %s computed %.4f" % (t, k + 1, printed, float(calc)))
            maxd[k] = max(maxd[k], d)
    truth("rows differing by more than 0.006 grain, per column: 2, 17, 15", nc == [2, 17, 15])
    flag(S, "p. 587 heads 150 and 182 differ from 154 and 189 of pp. 585 and 586")
    want = {1: (119.8, 120.3), 2: (153.9, 155.6), 3: (188.2, 191.3)}
    for k in (1, 2, 3):
        vals = [p3(ROWS3[t][k]) * 30 / T[t] for t in range(62, 86)]
        truth("scale implied by the rows of p. 587 (62 to 85 F), column %d: %s" % (k, want[k]), (round(float(min(vals)), 1), round(float(max(vals)), 1)) == want[k])
    truth("the printed heads 150 and 182 of p. 587 lie outside the implied scales (153.9 to 155.6 and 188.2 to 191.3); 154 and 189 lie inside", not (153.9 <= 150 <= 155.6) and not (188.2 <= 182 <= 191.3) and 153.9 <= 154 <= 155.6 and 188.2 <= 189 <= 191.3)
    # text numbers, p. 580: forces at 212, 180, 164, 152, 144, 138 printed 30, 15, 10, 7 1/2, 6, 5
    for t, v in ((212, 30), (180, 15), (164, 10), (152, F(15, 2)), (144, 6), (138, 5)):
        if abs(T[t] - v) > F(1, 2) * (1 if v < 10 else 1) - F(1, 2) + F(1, 10):
            flag(S, "p. 580 force at %d: printed %s, table %s" % (t, float(v), float(T[t])))
    nflags("Essay III table: 41 flags (Essay III table)", S, 41)
    chk("p. 580 table values 30, 15.15, 10.41, 7.81, 6.37, 5.44",
        [T[212], T[180], T[164], T[152], T[144], T[138]] == [F(30), F("15.15"), F("10.41"), F("7.81"), F("6.37"), F("5.44")], True)
    chk("differences 0, 0.15, 0.41, 0.31, 0.37, 0.44 (5 flags)", [T[180] - 15, T[164] - 10, T[152] - F(15, 2), T[144] - 6, T[138] - 5] == [F("0.15"), F("0.41"), F("0.31"), F("0.37"), F("0.44")], True)
    chk("59 F: 30 / 0.507 = 59.17 (printed 1/60)", F(round(float(30 / T[59]), 2)).limit_denominator(100), F("59.17"))
    chk("39 F: T(39) = 0.254 against half of T(59) = 0.2535", (T[39], T[59] / 2) == (F("0.254"), F("0.2535")), True)
    eff = (T[59] - T[39]) / 30
    chk("effective force (T59 - T39)/30 = 0.0084333 = 1/118.58 (printed 1/120)", F(round(float(1 / eff), 2)).limit_denominator(100), F("118.58"))
    chk("p. 584: T(60) - T(40) = 0.261 and T(72) - T(60) = 0.246", (T[60] - T[40], T[72] - T[60]) == (F("0.261"), F("0.246")), True)
    # tail: S2 = essay3_tail, no flags
    S2 = "essay3_tail"
    chk("p. 589: 3.52 - 1.7 = 1.82", F("3.52") - F("1.7"), F("1.82"))
    for name, d, grains, minutes, printed in (('exp 1', F(7, 4), 40, F(486, 60), 17), ('exp 2,3', F(5, 2), 40, F(3), 22.5)):
        per_min = F(grains) / minutes
        scaled = per_min * (F(13, 4) / d) ** 2
        if abs(float(scaled) - printed) > 0.5:
            flag(S2, "%s: %.2f against printed %s" % (name, float(scaled), printed))
    chk("spirit: 54 x (6/4)^2 = 121.5; / 25 = 4.86", (54 * F(9, 4), 54 * F(9, 4) / 25) == (F(243, 2), F("4.86")), True)
    ICE = [('Nov 5 night', 110, F(9), '.20'), ('Nov 5 10 AM', 25, F(5, 4), '.33'), ('Nov 29 1 PM', 24, F(7, 4), '.23'),
           ('Nov 29 PM', 84, F(37, 4), '.15'), ('Nov 30 night', 94, F(9), '.17'), ('Dec 19 PM', 75, F(8), '.16'),
           ('Dec 19 night', 33, F(11), '.05'), ('Dec 20 AM', 21, F(2), '.175')]
    for n, g, h, pr in ICE:
        c = F(g) / (h * 60)
        if abs(float(c) - float(pr)) > 0.006:
            flag(S2, "ice row %s: computed %.4f printed %s" % (n, float(c), pr))
    chk("De Saussure: 29.5/54 = 0.5463 against T(61) = 0.542", F(round(29.5 / 54, 4)).limit_denominator(10000), F("0.5463"))
    nflags("Essay III tail: 0 flags (Essay III tail)", S2, 0)


def s4_ch04():
    """comparison with chapter 4: 24 flags (chapter 4)"""
    S = "compare_ch04"

    def dalton(t):
        t = F(t).limit_denominator(100)
        lo = int(t // 1)
        if t == lo:
            return T[lo]
        return T[lo] + (t - lo) * (T[lo + 1] - T[lo])
    for t, r in sorted(ROBISON.items()):
        d = T[t]
        if r and abs(d - r) > d / 10:
            flag(S, "Robison %d: Dalton %s, Robison %s" % (t, float(d), float(r)))
    for t, w in sorted(WATT_I.items()):
        d = dalton(t)
        if abs(d - w) > d / 10:
            flag(S, "Watt I at %s: Dalton %s, Watt %s" % (t, float(d), float(w)))
    for t, w in sorted(WATT_IV.items()):
        d = float(dalton(F(t).limit_denominator(10)))
        if abs(d - w) > d / 10:
            flag(S, "Watt IV at %s: Dalton %s, Watt %s" % (t, d, w))
    for t in (52, 62, 72, 82, 92, 102, 112, 122, 132, 142, 152, 162, 172, 182):
        s = southern(t)
        d = float(T[t])
        if abs(d - s) > d / 10:
            flag(S, "Southern formula at %d: Dalton %s, Southern %s" % (t, d, s))
    for t, s in sorted(SOUTHERN_PTS.items()):
        if t <= 325:
            d = float(dalton(F(t).limit_denominator(10)))
            if abs(d - float(s)) > d / 10:
                flag(S, "Southern point %s: Dalton %s, Southern %s" % (t, d, s))
    nflags("comparison with chapter 4: 24 flags (chapter 4)", S, 24)
    nrob = len([x for x in FLAGS[S] if x.startswith("Robison")])
    nw1 = len([x for x in FLAGS[S] if x.startswith("Watt I ")])
    nw4 = len([x for x in FLAGS[S] if x.startswith("Watt IV")])
    nsf = len([x for x in FLAGS[S] if x.startswith("Southern formula")])
    nsp = len([x for x in FLAGS[S] if x.startswith("Southern point")])
    truth("flags by author: Robison 14, Watt I 7, Watt IV 0, Southern formula 2, Southern point 1", [nrob, nw1, nw4, nsf, nsp] == [14, 7, 0, 2, 1])
    chk("Dalton at 40 F is 2.63 times Robison's 0.1 (0.263 / 0.1)", T[40] / ROBISON[40], F("2.63"))
    chk("Dalton at 50 F against Robison 0.2: 0.375/0.2 = 1.875", T[50] / ROBISON[50], F("1.875"))
    rel = [abs(float(dalton(F(t))) / w - 1) for t, w in sorted(WATT_IV.items())]
    print_rel = max(rel)
    prec("Watt IV: the largest difference from Dalton over the 15 rows (213 to 268 F), per cent", "4.1", F(round(print_rel * 1e6), 10 ** 4), "H")
    chk("Watt IV has 15 rows", len(WATT_IV), 15)
    # Southern's formula: the formula at 212 against his point 29.8 and Dalton 30: the two checks of the formula
    chk("Southern's formula at 212 F is within 1 in 10 of his point 29.8", abs(southern(212) - 29.8) < 2.98, True)



# ------------------------------------------------------------------ section 5: bounds from all printed inputs
H = F(1, 2)          # half of an integer unit (a number printed without decimals)


def hu(s):
    """half unit of the last printed digit of the decimal string s"""
    return F(1, 2) / 10 ** decimals(s)


def thu(t):
    """half unit of a printed table row: three decimals below 80 F (',064'), two decimals from 80 F ('1. 00')"""
    return F(1, 2000) if t < 80 else F(1, 200)


def inside0(lo, hi):
    return lo <= 0 <= hi


def s5_bounds():
    # (a) ether at 62 F against water at 172 F (p. 565). Inputs: barometer 29.75, column 17.00, the readings 62, 102 and 212,
    # and the printed digit of the table row.
    def eth62(a, b, t, bpe, bpw, tv):
        return (a - b) - (tab(bpw - (bpe - t)) + tv)
    c = [F("29.75"), F("17.00"), F(62), F(102), F(212), F(0)]
    h = [hu("29.75"), hu("17.00"), H, H, H, thu(172)]
    lo, hi = corners(eth62, c, h)
    report("5a ether 62 F minus water at 172 F", lo, hi, eth62(*c))
    chk("5a centre 12.75 - 12.73", eth62(*c), F("0.02"))
    truth("5a zero inside the bound of the difference ether 62 F minus water 172 F", inside0(lo, hi))
    # (b) ether at 147 F against water at 257 F (p. 566): 35 inches of mercury raised, barometer 29.75
    def eth147(a, b, t, bpe, bpw, tv):
        return (a + b) - (tab(bpw + (t - bpe)) + tv)
    c = [F(35), F("29.75"), F(147), F(102), F(212), F(0)]
    h = [H, hu("29.75"), H, H, H, thu(257)]
    lo, hi = corners(eth147, c, h)
    report("5b ether 147 F minus water at 257 F", lo, hi, eth147(*c))
    chk("5b centre 64.75 - 64.82", eth147(*c), F("-0.07"))
    truth("5b zero inside the bound of the difference ether 147 F minus water 257 F", inside0(lo, hi))
    # (c) ether at 212 F against water at 322 F (pp. 567 to 568), in per cent of the table value.
    # Inputs: 29.5 (force of the confined air), 8.25 and 2.00 (parts), 16 (inches), the bath 212, the boiling points 102 and 212.
    def eth212(a, b, c2, d, bath, bpe, bpw, tv):
        fe = a * b / c2 + d
        return (fe / (tab(bpw + bath - bpe) + tv) - 1) * 100
    c = [F("29.5"), F("8.25"), F("2.00"), F(16), F(212), F(102), F(212), F(0)]
    h = [hu("29.5"), hu("8.25"), hu("2.00"), H, H, H, H, thu(322)]
    lo, hi = corners(eth212, c, h)
    report("5c ether 212 F against water at 322 F, per cent", lo, hi, eth212(*c))
    prec("5c ether against water at the equal distance: 0.3 per cent", "0.3", eth212(*c), "H")
    truth("5c zero inside the bound; the printed 0.3 per cent inside", inside0(lo, hi) and lo <= F("0.3") <= hi)
    # the same without the temperatures (the force alone), to show which inputs carry the bound
    lo2, hi2 = corners(lambda a, b, c2, d, tv: (a * b / c2 + d) - (T[322] + tv), c[:4] + [F(0)], h[:4] + [thu(322)])
    report("5c force of the ether alone minus the table at 322 F (temperatures held)", lo2, hi2, (c[0] * c[1] / c[2] + c[3]) - T[322])
    # (d) spirit of wine (p. 568): 58 1/2 inches at 212 F, boiling point 175; water at 249 F
    def spirit(a, bath, bps, bpw, tv):
        return (a / (tab(bpw + bath - bps) + tv) - 1) * 100
    c = [F(117, 2), F(212), F(175), F(212), F(0)]
    h = [F(1, 4), H, H, H, thu(249)]
    lo, hi = corners(spirit, c, h)
    report("5d spirit against water at 249 F, per cent", lo, hi, spirit(*c))
    prec("5d spirit against water at the equal distance: 2.1 per cent", "2.1", spirit(*c), "H")
    truth("5d zero inside the bound (the print 58 1/2 has the half unit 1/4)", inside0(lo, hi))
    # sensitivity (not a bound): the boiling point 179 that the thermometer showed at the start (p. 568)
    s179 = spirit(F(117, 2), F(212), F(179), F(212), F(0))
    OUT.append("5d sensitivity: boiling point 179 instead of 175 gives %.2f per cent" % float(s179))
    truth("5d sensitivity at 179 is 8.6 per cent", round(float(s179), 1) == 8.6)
    # (e) ammonia (p. 569): depression 4.3 inches at 60 F, boiling "near 140"; water at 212 - (140 - 60) = 132 F
    def ammonia(d, t, bpa, bpw, tv):
        return d - (tab(bpw - (bpa - t)) + tv)
    c = [F("4.3"), F(60), F(140), F(212), F(0)]
    h = [hu("4.3"), H, H, H, thu(132)]
    lo, hi = corners(ammonia, c, h)
    report("5e ammonia 4.3 minus water at 132 F", lo, hi, ammonia(*c))
    truth("5e zero outside the bound of the difference for ammonia (both ends negative)", not inside0(lo, hi) and hi < 0)
    # (f) muriate of lime (p. 569): boiling 230; the print says 18 degrees below, 230 - 212 = 18; four rows
    def muriate(pr, t, bpm, bpw, tv):
        return pr - (tab(t - (bpm - bpw)) + tv)
    for t, pr in ((55, "0.22"), (65, "0.30"), (70, "0.40"), (95, "0.90")):
        c = [F(pr), F(t), F(230), F(212), F(0)]
        h = [hu(pr), H, H, H, thu(t - 18)]
        lo, hi = corners(muriate, c, h)
        report("5f muriate of lime at %d F minus water at %d F" % (t, t - 18), lo, hi, muriate(*c))
        truth("5f muriate of lime at %d F: zero inside the bound only at 55, 70 and 95 F" % t, inside0(lo, hi) == (t != 65))
    # (g) text values of p. 580 against the table: each print has the half unit of its last digit, the temperature 1/2
    for t, v, vh in ((212, F(30), H), (180, F(15), H), (164, F(10), H), (152, F(15, 2), F(1, 4)), (144, F(6), H), (138, F(5), H)):
        lo, hi = corners(lambda vv, tt, tv: vv - (tab(tt) + tv), [v, F(t), F(0)], [vh, H, thu(t)])
        report("5g p. 580 print %s at %d F minus table" % (v, t), lo, hi, v - T[t])
        truth("5g p. 580 value at %d F: zero inside the bound" % t, inside0(lo, hi))
    # (h) the head of the essay: half the force 30 inches at 182 F, double at 252 F
    for t, mult in ((182, F(1, 2)), (252, F(2))):
        lo, hi = corners(lambda a, tt, tv: (tab(tt) + tv) - mult * a, [F(30), F(t), F(0)], [H, H, thu(t)])
        report("5h table at %d F minus %s of 30 inches" % (t, mult), lo, hi, T[t] - mult * 30)
    lo182, hi182 = corners(lambda a, tt, tv: (tab(tt) + tv) - a / 2, [F(30), F(182), F(0)], [H, H, thu(182)])
    truth("5h at 182 F zero outside the bound (the table is above half of 30)", lo182 > 0)
    lo252, hi252 = corners(lambda a, tt, tv: (tab(tt) + tv) - 2 * a, [F(30), F(252), F(0)], [H, H, thu(252)])
    truth("5h at 252 F zero inside the bound", inside0(lo252, hi252))
    # (i) the ratio 1 : 150 (p. 551)
    lo, hi = corners(lambda a, b: a / b, [F(30), F("0.200")], [hu("30.000"), hu("0.200")])
    report("5i e(212)/e(32)", lo, hi, F(30) / F("0.200"))
    truth("5i the printed 150 inside the bound of the ratio", lo <= 150 <= hi)
    # (j) the space of the air at 203 F (p. 572): p = 30, f = 25 printed; with the table force at 203 F
    lo, hi = corners(lambda p, f: p / (p - f), [F(30), F(25)], [H, H])
    report("5j p/(p - f) with the printed p = 30 and f = 25", lo, hi, F(6))
    truth("5j the printed 6 inside", lo <= 6 <= hi)
    lo, hi = corners(lambda p, t, tv: p / (p - (tab(t) + tv)), [F(30), F(203), F(0)], [H, H, thu(203)])
    chk("5j 6.1224/6 = 1.0204: the table force changes the printed 6 by 2.0 per cent", F(round(float((F(30) / (30 - T[203]) / 6 - 1) * 100), 1)).limit_denominator(10), F("2.0"))
    report("5j p/(p - f) with p = 30 and the table force at 203 F", lo, hi, F(30) / (30 - T[203]))
    truth("5j the printed 6 and the computed 6.1224 both inside", lo <= 6 <= hi and lo <= F(30) / (30 - T[203]) <= hi)
    # (k) the tail of Essay III: 59 F gives 30/0.507 = 59.17 (printed 1/60); the effective force over 39 to 59 F (printed 1/120).
    # Inputs: the pressure 30, the temperatures 59 and 39, the printed digit of each table row.
    lo, hi = corners(lambda p, t, tv: p / (tab(t) + tv), [F(30), F(59), F(0)], [H, H, thu(59)])
    report("5k 30/e(59)", lo, hi, F(30) / T[59])
    truth("5k the printed 60 inside", lo <= 60 <= hi)
    lo, hi = corners(lambda p, t1, t2, v1, v2: p / ((tab(t1) + v1) - (tab(t2) + v2)), [F(30), F(59), F(39), F(0), F(0)],
                     [H, H, H, thu(59), thu(39)])
    report("5k 1/effective force 30/(e(59) - e(39))", lo, hi, F(30) / (T[59] - T[39]))
    truth("5k the printed 120 inside", lo <= 120 <= hi)
    # (l) the zero of heat is bounded in 9.4 (ep94_numbers.py); nothing here


def s6_totals():
    keys = ["table_rule", "essay2", "essay3_table", "essay3_tail", "compare_ch04"]
    counts = [len(FLAGS.get(k, [])) for k in keys]
    chk("6 flags 17, 8, 41, 0, 24", counts, [17, 8, 41, 0, 24])
    chk("6 the flags of this episode add to 90", sum(counts), 90)
    pins = [
    "5a ether 62 F minus water at 172 F: centre 0.0200, bound -0.4350 to 0.4850",
    "5b ether 147 F minus water at 257 F: centre -0.0700, bound -2.0250 to 1.9550",
    "5c ether 212 F against water at 322 F, per cent: centre 0.2968, bound -1.7196 to 2.3666",
    "5c force of the ether alone minus the table at 322 F (temperatures held): centre 0.4075, bound -0.6801 to 1.4983",
    "5d spirit against water at 249 F, per cent: centre 2.0764, bound -0.7159 to 4.9576",
    "5d sensitivity: boiling point 179 instead of 175 gives 8.57 per cent",
    "5e ammonia 4.3 minus water at 132 F: centre -0.3000, bound -0.5500 to -0.0500",
    "5f muriate of lime at 55 F minus water at 37 F: centre -0.0170, bound -0.0350 to 0.0005",
    "5f muriate of lime at 65 F minus water at 47 F: centre -0.0390, bound -0.0625 to -0.0165",
    "5f muriate of lime at 70 F minus water at 52 F: centre -0.0010, bound -0.0275 to 0.0240",
    "5f muriate of lime at 95 F minus water at 77 F: centre -0.0100, bound -0.0610 to 0.0400",
    "5g p. 580 print 30 at 212 F minus table: centre 0.0000, bound -0.8050 to 0.8000",
    "5g p. 580 print 15 at 180 F minus table: centre -0.1500, bound -0.8300 to 0.5150",
    "5g p. 580 print 10 at 164 F minus table: centre -0.4100, bound -1.0500 to 0.2250",
    "5g p. 580 print 15/2 at 152 F minus table: centre -0.3100, bound -0.6650 to 0.0450",
    "5g p. 580 print 6 at 144 F minus table: centre -0.3700, bound -0.9550 to 0.2150",
    "5g p. 580 print 5 at 138 F minus table: centre -0.4400, bound -1.0200 to 0.1400",
    "5h table at 182 F minus 1/2 of 30 inches: centre 0.8600, bound 0.4250 to 1.3000",
    "5h table at 252 F minus 2 of 30 inches: centre 0.0500, bound -1.4200 to 1.5300",
    "5i e(212)/e(32): centre 150.0000, bound 149.6234 to 150.3784",
    "5j p/(p - f) with the printed p = 30 and f = 25: centre 6.0000, bound 5.0833 to 7.3750",
    "5j p/(p - f) with p = 30 and the table force at 203 F: centre 6.1224, bound 5.3982 to 7.1256",
    "5k 30/e(59): centre 59.1716, bound 57.1705 to 61.2450",
    "5k 1/effective force 30/(e(59) - e(39)): centre 118.5771, bound 110.4869 to 127.6151"
]
    for pn in pins:
        truth("6 pinned bound line: " + pn[:48], pn in OUT)
    chk("6 the chapter total 103 = 90 + 13 (Henry 8, absorption 4, diffusion 1 belong to 9.6 and 9.5)", 90 + 8 + 4 + 1, 103)


if __name__ == "__main__":
    s1_table()
    s2_essay2()
    s3_essay3()
    s4_ch04()
    s5_bounds()
    s6_totals()
    for line in OUT:
        print(line)
    for n in NOTES:
        print("NOTE", n)
    print(f"{N_CHECKS} checks")
    if FAILS:
        print("FAILED:", FAILS)
        sys.exit(1)
    print("PASS")

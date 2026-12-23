import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang83_p2_b3_c1_hh12(self):
    def fmt_num(val):
        return '(%s)' % val if val < 0 else '%s' % val

    def fmt_c_minus(val):
        if val > 0:
            return 'c - %s' % val
        if val < 0:
            return 'c + %s' % (-val)
        return 'c'

    def fmt_lin_c(coeff, const):
        c_part = 'c' if coeff == 1 else ('-c' if coeff == -1 else '%sc' % coeff)
        if const > 0:
            return '%s + %s' % (c_part, const)
        if const < 0:
            return '%s - %s' % (c_part, -const)
        return c_part

    def fmt_sq_diff(a, b):
        # Biểu diễn (a - b)^2 gọn đẹp với b có thể âm
        if b < 0:
            return '(%s + %s)^2' % (a, -b)
        return '(%s - %s)^2' % (a, b)

    # Sinh dữ liệu sao cho ABCD là hình vuông có tâm I, và đường thẳng qua I vuông góc (ABCD) cắt Oz tại S(0; 0; zS)
    while True:
        base = random.choice([(1, 2, 2), (1, 2, 2), (1, 2, 2), (1, 4, 8), (4, 4, 7)])
        perm = list(base)
        random.shuffle(perm)
        signs = [random.choice([-1, 1]) for _ in range(3)]
        n0 = (perm[0] * signs[0], perm[1] * signs[1], perm[2] * signs[2])
        h0 = int(round(math.sqrt(n0[0] ** 2 + n0[1] ** 2 + n0[2] ** 2)))

        scale_h = random.choice([1, 1, 2]) if h0 == 3 else 1
        h = h0 * scale_h
        SI_vec = (n0[0] * scale_h, n0[1] * scale_h, n0[2] * scale_h)

        # Tìm các cặp (IA, IB) nguyên trực giao với n0 và có độ dài bằng nhau
        pairs = []
        for u1 in range(-3, 4):
            for u2 in range(-3, 4):
                for u3 in range(-3, 4):
                    if (u1, u2, u3) == (0, 0, 0):
                        continue
                    if n0[0] * u1 + n0[1] * u2 + n0[2] * u3 == 0:
                        cx = n0[1] * u3 - n0[2] * u2
                        cy = n0[2] * u1 - n0[0] * u3
                        cz = n0[0] * u2 - n0[1] * u1
                        if cx % h0 == 0 and cy % h0 == 0 and cz % h0 == 0:
                            pairs.append(((u1, u2, u3), (cx // h0, cy // h0, cz // h0)))

        if not pairs:
            continue

        IA_vec, IB_vec = random.choice(pairs)
        if random.choice([True, False]):
            IB_vec = (-IB_vec[0], -IB_vec[1], -IB_vec[2])

        zS = random.randint(-4, 4)
        S = (0, 0, zS)
        I = (SI_vec[0], SI_vec[1], zS + SI_vec[2])
        A = (I[0] + IA_vec[0], I[1] + IA_vec[1], I[2] + IA_vec[2])
        B = (I[0] + IB_vec[0], I[1] + IB_vec[1], I[2] + IB_vec[2])
        C = (I[0] - IA_vec[0], I[1] - IA_vec[1], I[2] - IA_vec[2])
        D = (I[0] - IB_vec[0], I[1] - IB_vec[1], I[2] - IB_vec[2])

        BA = (A[0] - B[0], A[1] - B[1], A[2] - B[2])
        BC = (C[0] - B[0], C[1] - B[1], C[2] - B[2])

        # Đảm bảo tọa độ gọn và các thành phần z của BA, BC đều khác 0 để giải hệ c dễ trình bày
        all_coords = A + B + C + D + I + S
        if max(abs(v) for v in all_coords) > 9:
            continue
        if BA[2] == 0 or BC[2] == 0:
            continue

        BA2 = BA[0] ** 2 + BA[1] ** 2 + BA[2] ** 2
        BC2 = BC[0] ** 2 + BC[1] ** 2 + BC[2] ** 2
        if BA2 != BC2 or BA[0] * BC[0] + BA[1] * BC[1] + BA[2] * BC[2] != 0:
            continue

        S_day = BA2
        V_frac = Fraction(h * S_day, 3)
        if V_frac.denominator != 1:
            continue
        V_actual = int(V_frac)
        if V_actual <= 0:
            continue
        break

    # Random trạng thái đúng/sai cho 4 ý (đảm bảo 1 <= số ý đúng <= 3)
    valid_tf = [
        (tf_a, tf_b, tf_c, tf_d)
        for tf_a in (True, False)
        for tf_b in (True, False)
        for tf_c in (True, False)
        for tf_d in (True, False)
        if 1 <= (int(tf_a) + int(tf_b) + int(tf_c) + int(tf_d)) <= 3
    ]
    tf_a, tf_b, tf_c, tf_d = random.choice(valid_tf)

    # Ý a): Trung điểm I của AC
    if tf_a:
        I_given = I
    else:
        while True:
            idx = random.randint(0, 2)
            delta = random.choice([-2, -1, 1, 2])
            cand = list(I)
            cand[idx] += delta
            if tuple(cand) != I:
                I_given = tuple(cand)
                break

    stmt_a = '%sTrung điểm của đoạn thẳng $AC$ là điểm $I(%s; %s; %s)$' % (
        '\\True ' if tf_a else '  ',
        I_given[0], I_given[1], I_given[2]
    )

    # Ý b): Tam giác ABC vuông cân tại B
    if tf_b:
        stmt_b = '\\True Tam giác $ABC$ vuông cân tại $B$'
        tri_type = 'vuong_can_B'
    else:
        tri_type = random.choice(['vuong_can_A', 'deu'])
        if tri_type == 'vuong_can_A':
            stmt_b = '  Tam giác $ABC$ vuông cân tại $A$'
        else:
            stmt_b = '  Tam giác $ABC$ là tam giác đều'

    # Ý c): Tọa độ đỉnh D của hình vuông ABCD
    if tf_c:
        D_given = D
    else:
        while True:
            cand = list(D)
            if cand[1] != cand[2] and random.choice([True, False]):
                cand[1], cand[2] = cand[2], cand[1]
            else:
                idx = random.randint(0, 2)
                cand[idx] += random.choice([-2, -1, 1, 2])
            if tuple(cand) != D:
                D_given = tuple(cand)
                break

    stmt_c = '%sĐiểm $D$ có tọa độ là $(%s; %s; %s)$' % (
        '\\True ' if tf_c else '  ',
        D_given[0], D_given[1], D_given[2]
    )

    # Ý d): Thể tích khối chóp tứ giác đều S.ABCD với S thuộc Oz
    if tf_d:
        V_given = V_actual
    else:
        while True:
            V_given = V_actual + random.choice([-6, -4, -3, 3, 4, 6, 9])
            if V_given > 0 and V_given != V_actual:
                break

    stmt_d = '%sNếu điểm $S$ thuộc trục $Oz$ và $S.ABCD$ là hình chóp tứ giác đều thì thể tích khối chóp $S.ABCD$ bằng $%s$' % (
        '\\True ' if tf_d else '  ',
        V_given
    )

    # Đặt thứ tự a, b, c, d khớp vị trí {list_1[1]}, {list_1[2]}, {list_1[3]}, {list_1[0]} của \choiceTFn
    list_1 = [stmt_d, stmt_a, stmt_b, stmt_c]

    noidungcauhoi = (
        'Trong không gian với hệ trục tọa độ $Oxyz$, cho ba điểm $A(%s; %s; %s)$, $B(%s; %s; %s)$ và $C(%s; %s; %s)$. '
        'Gọi $D$ là điểm sao cho tứ giác $ABCD$ là hình vuông.\n'
    ) % (
        A[0], A[1], A[2],
        B[0], B[1], B[2],
        C[0], C[1], C[2]
    )

    # Chi tiết giải ý b)
    if tf_b:
        kl_b = 'Suy ra tam giác $ABC$ vuông cân tại $B$. Vậy b) đúng.'
    elif tri_type == 'vuong_can_A':
        kl_b = 'Suy ra tam giác $ABC$ vuông cân tại $B$ (không vuông tại $A$). Vậy b) sai.'
    else:
        kl_b = 'Suy ra tam giác $ABC$ vuông cân tại $B$ (không phải tam giác đều). Vậy b) sai.'

    # Chi tiết giải ý d): tìm S -> tính chiều cao SI -> diện tích đáy S_ABCD -> thể tích V
    IS_z_expr = fmt_c_minus(I[2])
    IS_z_parens = '(%s)' % IS_z_expr if I[2] != 0 else 'c'
    const_eq1 = (-I[0]) * BA[0] + (-I[1]) * BA[1] - I[2] * BA[2]
    const_eq2 = (-I[0]) * BC[0] + (-I[1]) * BC[1] - I[2] * BC[2]
    lin_eq1 = fmt_lin_c(BA[2], const_eq1)
    lin_eq2 = fmt_lin_c(BC[2], const_eq2)

    SI_sq = h ** 2

    loigiai = (
        'a) Trung điểm của đoạn thẳng $AC$ là $I\\left(\\dfrac{%s + %s}{2}; \\dfrac{%s + %s}{2}; \\dfrac{%s + %s}{2}\\right) = (%s; %s; %s)$. '
        'Vậy a) %s.\\\\\n'
        'b) Ta có $\\overrightarrow{BA} = (%s; %s; %s)$ và $\\overrightarrow{BC} = (%s; %s; %s)$.\\\\\n'
        'Khi đó $BA = \\sqrt{%s^2 + %s^2 + %s^2} = \\sqrt{%s}$, $BC = \\sqrt{%s^2 + %s^2 + %s^2} = \\sqrt{%s}$, suy ra $BA = BC$.\\\\\n'
        'Mặt khác $\\overrightarrow{BA} \\cdot \\overrightarrow{BC} = %s \\cdot %s + %s \\cdot %s + %s \\cdot %s = 0$, suy ra $BA \\perp BC$.\\\\\n'
        '%s\\\\\n'
        'c) Tứ giác $ABCD$ là hình vuông nên $\\overrightarrow{AD} = \\overrightarrow{BC}$, suy ra $D = A + C - B = (%s; %s; %s)$. '
        'Vậy c) %s.\\\\\n'
        'd) Vì $S \\in Oz$ nên $S(0; 0; c)$. Do $S.ABCD$ là hình chóp tứ giác đều có tâm đáy là $I(%s; %s; %s)$ nên $SI \\perp (ABCD)$.\\\\\n'
        'Ta có $\\overrightarrow{IS} = (%s; %s; %s)$ vuông góc với $\\overrightarrow{BA} = (%s; %s; %s)$ và $\\overrightarrow{BC} = (%s; %s; %s)$, nên:\n'
        '$$\\begin{aligned}\n'
        '&\\begin{cases} \\overrightarrow{IS} \\cdot \\overrightarrow{BA} = 0 \\\\ \\overrightarrow{IS} \\cdot \\overrightarrow{BC} = 0 \\end{cases} '
        '\\Leftrightarrow \\begin{cases} %s \\cdot %s + %s \\cdot %s + %s \\cdot %s = 0 \\\\ %s \\cdot %s + %s \\cdot %s + %s \\cdot %s = 0 \\end{cases} \\\\\n'
        '&\\Leftrightarrow \\begin{cases} %s = 0 \\\\ %s = 0 \\end{cases} \\Leftrightarrow c = %s.\n'
        '\\end{aligned}$$\n'
        'Suy ra $S(0; 0; %s)$.\\\\\n'
        '- Chiều cao của hình chóp là: $SI = \\sqrt{%s + %s + %s} = \\sqrt{%s} = %s$.\\\\\n'
        '- Diện tích đáy hình vuông $ABCD$ là: $S_{ABCD} = AB^2 = %s$.\\\\\n'
        '- Thể tích khối chóp $S.ABCD$ là: $V_{S.ABCD} = \\dfrac{1}{3} \\cdot SI \\cdot S_{ABCD} = \\dfrac{1}{3} \\cdot %s \\cdot %s = %s$. '
        'Vậy d) %s.'
    ) % (
        A[0], fmt_num(C[0]), A[1], fmt_num(C[1]), A[2], fmt_num(C[2]), I[0], I[1], I[2],
        'đúng' if tf_a else 'sai',
        BA[0], BA[1], BA[2], BC[0], BC[1], BC[2],
        fmt_num(BA[0]), fmt_num(BA[1]), fmt_num(BA[2]), BA2,
        fmt_num(BC[0]), fmt_num(BC[1]), fmt_num(BC[2]), BC2,
        fmt_num(BA[0]), fmt_num(BC[0]), fmt_num(BA[1]), fmt_num(BC[1]), fmt_num(BA[2]), fmt_num(BC[2]),
        kl_b,
        D[0], D[1], D[2],
        'đúng' if tf_c else 'sai',
        I[0], I[1], I[2],
        -I[0], -I[1], IS_z_expr, BA[0], BA[1], BA[2], BC[0], BC[1], BC[2],
        fmt_num(-I[0]), fmt_num(BA[0]), fmt_num(-I[1]), fmt_num(BA[1]), IS_z_parens, fmt_num(BA[2]),
        fmt_num(-I[0]), fmt_num(BC[0]), fmt_num(-I[1]), fmt_num(BC[1]), IS_z_parens, fmt_num(BC[2]),
        lin_eq1, lin_eq2, zS,
        zS,
        fmt_sq_diff(S[0], I[0]), fmt_sq_diff(S[1], I[1]), fmt_sq_diff(S[2], I[2]), SI_sq, h,
        S_day,
        h, S_day, V_actual,
        'đúng' if tf_d else 'sai'
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choiceTFn \n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '{' + str(list_1[0]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

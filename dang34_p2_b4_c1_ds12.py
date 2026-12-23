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
    QApplication, QWidget, QMainWindow, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QWidget, QMainWindow, QVBoxLayout, QHBoxLayout,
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


def bt_dang34_p2_b4_c1_ds12(self):
    def fmt_poly(coeffs):
        # coeffs = [(deg, coeff), ...] theo thu tu giam dan
        parts = []
        for deg, c in coeffs:
            if c == 0:
                continue
            sign = '' if not parts else (' + ' if c > 0 else ' - ')
            if not parts and c < 0:
                sign = '-'
            ac = abs(c)
            if deg == 0:
                term = str(ac)
            elif deg == 1:
                term = 'x' if ac == 1 else '%sx' % ac
            else:
                term = ('x^%s' % deg) if ac == 1 else ('%sx^%s' % (ac, deg))
            parts.append(sign + term)
        return ''.join(parts) if parts else '0'

    def fmt_signed_frac_part(r, denom_tex):
        if r > 0:
            return ' + \\dfrac{%s}{%s}' % (r, denom_tex)
        return ' - \\dfrac{%s}{%s}' % (-r, denom_tex)

    def fmt_frac_tex(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        if fr.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (-fr.numerator, fr.denominator)
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    def fmt_num_parens(v):
        return '(%s)' % v if v < 0 else str(v)

    # Sinh thông số hàm f(x) = a*x + b + (a*d^2)/(x - x0) với a in {-1, 1}, c0 = b - a*x0 chẵn khác 0
    while True:
        a = random.choice([1, 1, -1])
        x0 = random.choice([-3, -2, -1, 1, 1, 2, 3])
        d = random.choice([1, 1, 2])
        c0 = random.choice([-4, -2, -2, 2, 2, 4])
        b = c0 + a * x0
        if b == 0:
            continue

        r = a * (d ** 2)
        B_num = b - a * x0  # = c0 != 0
        C_num = r - b * x0
        if C_num == 0:
            continue
        break

    denom_tex = fmt_poly([(1, 1), (0, -x0)])
    num_tex = fmt_poly([(2, a), (1, B_num), (0, C_num)])
    asym_tex = fmt_poly([(1, a), (0, b)])

    x_left = x0 - d
    x_right = x0 + d
    y_left = a * x_left + b + r // (-d)
    y_right = a * x_right + b + r // d

    if a > 0:
        A_pt = (x_left, y_left)    # Cực đại
        B_pt = (x_right, y_right)  # Cực tiểu
    else:
        A_pt = (x_right, y_right)  # Cực đại
        B_pt = (x_left, y_left)    # Cực tiểu

    dx = B_pt[0] - A_pt[0]
    dy = B_pt[1] - A_pt[1]
    AB_sq = dx ** 2 + dy ** 2
    AB_coef = 2 * d
    AB_true_tex = '%s\\sqrt{5}' % AB_coef

    # Đường thẳng AB: y = 2a*x + c0 cắt Ox tại M(-c0/(2a), 0) và Oy tại N(0, c0)
    m_AB = 2 * a
    x_M_frac = Fraction(-c0, m_AB)
    y_N = c0
    OM_abs = abs(x_M_frac)
    ON_abs = abs(y_N)
    S_tri_frac = Fraction(1, 2) * OM_abs * ON_abs
    assert S_tri_frac.denominator == 1
    S_tri = int(S_tri_frac)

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

    # Ý a): Đường tiệm cận xiên
    if tf_a:
        asym_given_tex = asym_tex
    else:
        while True:
            b_wrong = b + random.choice([-2, -1, 1, 2])
            if b_wrong != b and b_wrong != 0:
                asym_given_tex = fmt_poly([(1, a), (0, b_wrong)])
                break
    stmt_a = '%sĐường tiệm cận xiên của đồ thị $(C)$ là đường thẳng $y = %s$' % (
        '\\True ' if tf_a else '  ',
        asym_given_tex
    )

    # Ý b): Điểm cực đại A
    if tf_b:
        A_given = A_pt
    else:
        if random.choice([True, False]):
            A_given = B_pt
        else:
            A_given = (A_pt[0], A_pt[1] + random.choice([-2, 2]))
    stmt_b = '%sĐiểm cực đại của đồ thị $(C)$ là $A(%s; %s)$' % (
        '\\True ' if tf_b else '  ',
        A_given[0], A_given[1]
    )

    # Ý c): Độ dài đoạn thẳng AB
    if tf_c:
        AB_given_tex = AB_true_tex
    else:
        wrong_AB_pool = [
            str(4 * d),
            '%s\\sqrt{3}' % (2 * d),
            '%s\\sqrt{2}' % (2 * d),
            str(2 * d),
        ]
        AB_given_tex = random.choice(wrong_AB_pool)
    stmt_c = '%sĐộ dài đoạn thẳng $AB$ bằng $%s$' % (
        '\\True ' if tf_c else '  ',
        AB_given_tex
    )

    # Ý d): Diện tích tam giác tạo bởi đường thẳng AB và Ox, Oy
    if tf_d:
        S_given = S_tri
    else:
        S_given = random.choice([s for s in [1, 2, 3, 4, 8, 9] if s != S_tri])
    stmt_d = '%sĐường thẳng $AB$ cắt hai trục tọa độ $Ox, Oy$ tạo thành một tam giác có diện tích bằng $%s$' % (
        '\\True ' if tf_d else '  ',
        S_given
    )

    list_1 = [stmt_d, stmt_a, stmt_b, stmt_c]

    noidungcauhoi = (
        'Cho hàm số $y = f(x) = \\dfrac{%s}{%s}$ có đồ thị $(C)$. '
        'Gọi $A, B$ lần lượt là điểm cực đại và điểm cực tiểu của đồ thị $(C)$.\n'
        % (num_tex, denom_tex)
    )

    # Đạo hàm f'(x) = (a*(x-x0)^2 - r)/(x-x0)^2 = (a*x^2 - 2*a*x0*x + a*x0^2 - r)/(x-x0)^2
    d_B = -2 * a * x0
    d_C = a * (x0 ** 2) - r
    dnum_tex = fmt_poly([(2, a), (1, d_B), (0, d_C)])
    frac_r_tex = fmt_signed_frac_part(r, denom_tex)
    line_AB_tex = fmt_poly([(1, m_AB), (0, c0)])

    if a > 0:
        sign_desc = (
            'Hàm số đồng biến trên các khoảng $(-\\infty; %s)$ và $(%s; +\\infty)$, nghịch biến trên các khoảng $(%s; %s)$ và $(%s; %s)$.'
            % (x_left, x_right, x_left, x0, x0, x_right)
        )
    else:
        sign_desc = (
            'Hàm số nghịch biến trên các khoảng $(-\\infty; %s)$ và $(%s; +\\infty)$, đồng biến trên các khoảng $(%s; %s)$ và $(%s; %s)$.'
            % (x_left, x_right, x_left, x0, x0, x_right)
        )

    loigiai = (
        'Tập xác định: $D = \\mathbb{R} \\setminus \\{%s\\}$.\\\\\n'
        'Ta có $y = f(x) = \\dfrac{%s}{%s} = %s%s$.\\\\\n'
        'a) Ta có $\\lim\\limits_{x \\to \\pm\\infty} \\left[f(x) - (%s)\\right] = \\lim\\limits_{x \\to \\pm\\infty} \\left(%s\\right) = 0$. '
        'Suy ra đường tiệm cận xiên của $(C)$ là $y = %s$. Vậy a) %s.\\\\\n'
        'b) Đạo hàm: $f\'(x) = %s - \\dfrac{%s}{(%s)^2} = \\dfrac{%s}{(%s)^2}$.\\\\\n'
        'Giải $f\'(x) = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow \\left[\\begin{array}{l} x = %s \\\\ x = %s \\end{array}\\right.$.\\\\\n'
        '%s\\\\\n'
        'Suy ra điểm cực đại là $A(%s; %s)$ và điểm cực tiểu là $B(%s; %s)$. Vậy b) %s.\\\\\n'
        'c) Độ dài đoạn thẳng $AB = \\sqrt{(%s - %s)^2 + (%s - %s)^2} = \\sqrt{%s} = %s$. Vậy c) %s.\\\\\n'
        'd) Phương trình đường thẳng $AB$ là $y = %s$.\\\\\n'
        'Đường thẳng $AB$ cắt $Ox$ tại $M\\left(%s; 0\\right)$ và cắt $Oy$ tại $N(0; %s)$.\\\\\n'
        'Diện tích tam giác $OMN$ là $S = \\dfrac{1}{2} \\cdot OM \\cdot ON = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s$. Vậy d) %s.'
    ) % (
        x0,
        num_tex, denom_tex, asym_tex, frac_r_tex,
        asym_tex, '\\dfrac{%s}{%s}' % (r, denom_tex),
        asym_tex, 'đúng' if tf_a else 'sai',
        a, fmt_num_parens(r), denom_tex, dnum_tex, denom_tex,
        dnum_tex, x_left, x_right,
        sign_desc,
        A_pt[0], A_pt[1], B_pt[0], B_pt[1], 'đúng' if tf_b else 'sai',
        B_pt[0], fmt_num_parens(A_pt[0]), B_pt[1], fmt_num_parens(A_pt[1]), AB_sq, AB_true_tex, 'đúng' if tf_c else 'sai',
        line_AB_tex,
        fmt_frac_tex(x_M_frac), y_N,
        fmt_frac_tex(OM_abs), ON_abs, S_tri, 'đúng' if tf_d else 'sai'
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

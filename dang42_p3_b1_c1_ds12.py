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


def bt_dang42_p3_b1_c1_ds12(self):
    def fmt_lead(c):
        if c == 1:
            return ''
        if c == -1:
            return '-'
        return str(c)

    def fmt_x_pow(p):
        if p == 1:
            return 'x'
        return 'x^%s' % str(p)

    def fmt_lin_pow(b, r):
        if b > 0:
            core = '(x - %s)' % str(b)
        else:
            core = '(x + %s)' % str(-b)
        if r == 1:
            return core
        return '%s^%s' % (core, str(r))

    dang = random.choice(['1', '1', '2', '3'])
    x_sym = sp.Symbol('x')

    if dang == '1':
        # Dạng f'(x) = c * x^p * (x^2 - a^2)^q
        c = random.choice([-2, -1, 1, 1, 2])
        a = randint(2, 7)
        p, q = random.choice([(1, 1), (1, 1), (2, 1), (1, 2), (3, 1)])
        a2 = a * a
        q_str = '' if q == 1 else '^%s' % str(q)
        fprime_tex = '%s%s(x^2 - %s)%s' % (fmt_lead(c), fmt_x_pow(p), str(a2), q_str)
        fprime_expr = c * (x_sym ** p) * ((x_sym ** 2 - a2) ** q)
        extra_note = ''

    elif dang == '2':
        # Dạng f'(x) = c * x^p * (x^2 - a^2) * (x - b)^r
        c = random.choice([-1, 1])
        a = randint(1, 5)
        a2 = a * a
        b_pool = [v for v in range(-6, 7) if v not in (0, a, -a)]
        b = random.choice(b_pool)
        p, r = random.choice([(1, 1), (2, 1), (1, 2), (2, 2)])
        fprime_tex = '%s%s(x^2 - %s)%s' % (fmt_lead(c), fmt_x_pow(p), str(a2), fmt_lin_pow(b, r))
        fprime_expr = c * (x_sym ** p) * (x_sym ** 2 - a2) * ((x_sym - b) ** r)
        extra_note = ''

    else:
        # Dạng f'(x) = c * x^p * (x^2 - a^2) * (x^2 + d)
        c = random.choice([-2, -1, 1, 2])
        a = randint(1, 6)
        a2 = a * a
        d_val = random.choice([1, 2, 3, 4, 9])
        p = random.choice([1, 2, 3])
        fprime_tex = '%s%s(x^2 - %s)(x^2 + %s)' % (fmt_lead(c), fmt_x_pow(p), str(a2), str(d_val))
        fprime_expr = c * (x_sym ** p) * (x_sym ** 2 - a2) * (x_sym ** 2 + d_val)
        extra_note = ' (do $x^2 + %s > 0,\\ \\forall x \\in \\mathbb{R}$)' % str(d_val)

    # Phân tích nghiệm và bội nghiệm bằng SymPy
    roots_dict = sp.roots(sp.Poly(fprime_expr, x_sym), x_sym)
    real_roots = sorted([(int(r), int(m)) for r, m in roots_dict.items() if r.is_real], key=lambda item: item[0])
    sorted_vals = [item[0] for item in real_roots]

    # Tính dấu của f'(x) trên từng khoảng
    test_points = [Fraction(sorted_vals[0]) - 1]
    for idx in range(len(sorted_vals) - 1):
        test_points.append(Fraction(sorted_vals[idx] + sorted_vals[idx + 1], 2))
    test_points.append(Fraction(sorted_vals[-1]) + 1)

    signs = []
    for pt in test_points:
        val = fprime_expr.subs(x_sym, sp.Rational(pt.numerator, pt.denominator))
        signs.append('+' if val > 0 else '-')

    extremum_roots = []
    for idx, (r_val, mult) in enumerate(real_roots):
        if signs[idx] != signs[idx + 1]:
            extremum_roots.append(r_val)

    kq = len(extremum_roots)

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hàm số $y = f(x)$ có đạo hàm $f\'(x) = %s,\\ \\forall x \\in \\mathbb{R}$. '
        'Hàm số $y = f(x)$ có tất cả bao nhiêu điểm cực trị?\n'
        % fprime_tex
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    # Tạo dòng liệt kê nghiệm và bội nghiệm cho lời giải
    eq_rows = ' \\\\ '.join(['x = %s' % str(r_val) for r_val, _ in real_roots])
    mult_descs = []
    for r_val, mult in real_roots:
        if mult == 1:
            mult_descs.append('$x = %s$ (nghiệm đơn)' % str(r_val))
        else:
            parity = 'bội lẻ' if mult % 2 == 1 else 'bội chẵn'
            mult_descs.append('$x = %s$ (nghiệm bội $%s$ -- %s)' % (str(r_val), str(mult), parity))

    root_headers = ','.join(['$%s$' % str(r_val) for r_val in sorted_vals])
    tab_line_items = []
    for idx, sgn in enumerate(signs):
        tab_line_items.append(sgn)
        if idx < len(sorted_vals):
            tab_line_items.append('0')
    tab_line_str = ','.join(tab_line_items)
    espcl_val = '2' if len(sorted_vals) <= 3 else '1.6'

    ext_list_str = ', '.join(['$x = %s$' % str(v) for v in extremum_roots])
    non_ext_roots = [r_val for r_val, _ in real_roots if r_val not in extremum_roots]
    if non_ext_roots:
        non_ext_str = ' và không đổi dấu khi đi qua %s' % ', '.join(['$x = %s$' % str(v) for v in non_ext_roots])
    else:
        non_ext_str = ''

    # Nội dung lời giải chi tiết
    loigiai = (
        'Ta có $f\'(x) = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow \\left[\\begin{array}{l} %s \\end{array}\\right.$%s.\\\\\n'
        'Trong đó các nghiệm là: %s.\\\\\n'
        'Bảng xét dấu của $f\'(x)$:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[deltacl=0.5,espcl=%s,lgt=2]\n'
        '{$x$/1,$f\'(x)$/1}\n'
        '{$-\\infty$,%s,$+\\infty$}\n'
        '\\tkzTabLine{,%s,}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        'Từ bảng xét dấu ta thấy $f\'(x)$ đổi dấu khi đi qua các điểm %s%s.\\\\\n'
        'Vậy hàm số $y = f(x)$ có tất cả $%s$ điểm cực trị.'
        % (
            fprime_tex, eq_rows, extra_note,
            '; '.join(mult_descs),
            espcl_val, root_headers, tab_line_str,
            ext_list_str, non_ext_str, str(kq),
        )
    )

    # Xuất câu trắc nghiệm
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

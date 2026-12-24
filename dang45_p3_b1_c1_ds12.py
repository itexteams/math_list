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


def bt_dang45_p3_b1_c1_ds12(self):
    def _term_poly(coef, var_pow, is_first=False):
        if coef == 0:
            return ''
        if is_first:
            sign = '-' if coef < 0 else ''
        else:
            sign = ' - ' if coef < 0 else ' + '
        mag = abs(coef)
        coef_str = '' if (mag == 1 and var_pow != '') else str(mag)
        return '%s%s%s' % (sign, coef_str, var_pow)

    def _cost_val(a_val, b_val, c_val, t_val):
        return a_val * (t_val ** 3) + b_val * (t_val ** 2) + c_val * t_val

    def _is_increasing_cost(a_val, b_val, c_val, t_max_val):
        if c_val <= 0:
            return False
        deriv_end = 3 * a_val * (t_max_val ** 2) + 2 * b_val * t_max_val + c_val
        if a_val < 0:
            return deriv_end >= 0
        if a_val > 0:
            if deriv_end <= 0:
                return False
            # Đỉnh parabol đạo hàm t_v = -b / (3a)
            if 0 < -b_val < 3 * a_val * t_max_val:
                return (3 * a_val * c_val - b_val * b_val) > 0
            return True
        return False

    def _eq_detail(t_val, c_val, c_total, a_val, b_val, eq_idx):
        c3 = t_val ** 3
        c2 = t_val ** 2
        c1_term = c_val * t_val
        rhs_mid = c_total - c1_term
        rhs_simp = a_val * t_val + b_val
        a_simp = _term_poly(t_val, 'a', is_first=True)
        if t_val == 1:
            return (
                '$C(1) = %s \\Leftrightarrow a + b + %s = %s '
                '\\Leftrightarrow a + b = %s \\quad (%s)$'
            ) % (c_total, c1_term, c_total, rhs_simp, eq_idx)
        return (
            '$C(%s) = %s \\Leftrightarrow %sa + %sb + %s = %s '
            '\\Leftrightarrow %sa + %sb = %s \\Leftrightarrow %s + b = %s \\quad (%s)$'
        ) % (t_val, c_total, c3, c2, c1_term, c_total, c3, c2, rhs_mid, a_simp, rhs_simp, eq_idx)

    c_choices = [18, 20, 24, 25, 28, 30, 32, 35, 36, 40, 45]
    a_choices = [-5, -4, -3, -2, -1, 1, 2, 3]
    t_triples = [
        (1, 3, 2, 5),
        (1, 4, 2, 5),
        (1, 4, 3, 5),
        (1, 4, 2, 6),
        (1, 4, 3, 6),
        (1, 5, 2, 6),
        (1, 5, 3, 6),
        (1, 5, 4, 6),
        (2, 4, 3, 5),
        (2, 5, 3, 6),
        (2, 5, 4, 6),
    ]

    candidates = []
    for t1, t2, t_ask, t_max in t_triples:
        for c in c_choices:
            for a in a_choices:
                for b in range(-6, 22):
                    if b == 0:
                        continue
                    if not _is_increasing_cost(a, b, c, t_max):
                        continue
                    c1 = _cost_val(a, b, c, t1)
                    c2 = _cost_val(a, b, c, t2)
                    c_ask = _cost_val(a, b, c, t_ask)
                    if not (15 <= c1 < c2 <= 1200):
                        continue
                    if not (20 <= c_ask <= 999):
                        continue
                    if c_ask == c1 or c_ask == c2:
                        continue
                    candidates.append((t1, t2, t_ask, t_max, a, b, c, c1, c2, c_ask))

    t1, t2, t_ask, t_max, a, b, c, c1, c2, c_ask = random.choice(candidates)

    ct_expr = '%s%s + %st' % (
        _term_poly(a, 't^3', is_first=True),
        _term_poly(b, 't^2', is_first=False),
        c,
    )

    eq1_tex = _eq_detail(t1, c, c1, a, b, 1)
    eq2_tex = _eq_detail(t2, c, c2, a, b, 2)

    a_t1_str = _term_poly(t1, 'a', is_first=True)
    a_t2_str = _term_poly(t2, 'a', is_first=True)
    rhs1_simp = a * t1 + b
    rhs2_simp = a * t2 + b

    # Bieu dien phep tinh C(t_ask) theo a, b, c
    b_eval_sign = '+' if b > 0 else '-'
    b_eval_abs = abs(b)
    eval_expr = '%s \\cdot %s^3 %s %s \\cdot %s^2 + %s \\cdot %s' % (
        a, t_ask, b_eval_sign, b_eval_abs, t_ask, c, t_ask
    )

    noidungcauhoi = (
        'Một công ty sử dụng thiết bị bay không người lái để giao hàng. '
        'Chi phí vận hành tính theo giờ bay $t$ ($0 \\le t \\le %s$) được mô tả bởi hàm số '
        '$C(t) = at^3 + bt^2 + %st$ (nghìn đồng). Chi phí vận hành sau $%s$ giờ bay và sau '
        '$%s$ giờ bay lần lượt là $%s$ nghìn đồng và $%s$ nghìn đồng. '
        'Chi phí vận hành sau $%s$ giờ bay đầu tiên là bao nhiêu nghìn đồng?'
    ) % (t_max, c, t1, t2, c1, c2, t_ask)

    loigiai = (
        'Theo giả thiết, chi phí vận hành sau $%s$ giờ bay là $%s$ nghìn đồng nên:\\\\\n'
        '%s.\\\\\n'
        'Chi phí vận hành sau $%s$ giờ bay là $%s$ nghìn đồng nên:\\\\\n'
        '%s.\\\\\n'
        'Từ $(1)$ và $(2)$ ta có hệ phương trình:\\\\\n'
        '$\\begin{cases} %s + b = %s \\\\ %s + b = %s \\end{cases} '
        '\\Leftrightarrow \\begin{cases} a = %s \\\\ b = %s \\end{cases}$.\\\\\n'
        'Suy ra $C(t) = %s$.\\\\\n'
        'Vậy chi phí vận hành sau $%s$ giờ bay đầu tiên là:\\\\\n'
        '$C(%s) = %s = %s$ (nghìn đồng).'
    ) % (
        t1, c1, eq1_tex,
        t2, c2, eq2_tex,
        a_t1_str, rhs1_simp, a_t2_str, rhs2_simp, a, b,
        ct_expr,
        t_ask, t_ask, eval_expr, c_ask,
    )

    dapan = ' \\shortans[0]{$%s$} ' % (c_ask)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content

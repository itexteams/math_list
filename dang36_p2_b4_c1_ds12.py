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


def bt_dang36_p2_b4_c1_ds12(self):
    def fmt_num_comma(fr):
        if fr.denominator == 1:
            return '%s' % fr.numerator
        val = float(fr)
        s = ('%.4f' % val).rstrip('0').rstrip('.')
        return s.replace('.', ',')

    def fmt_frac(fr):
        if fr.denominator == 1:
            return '%s' % fr.numerator
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    def fmt_lin(a_coef, b_coef):
        base = 'x' if a_coef == 1 else '%sx' % a_coef
        if b_coef == 0:
            return base
        return '%s + %s' % (base, b_coef)

    while True:
        x0 = randint(1, 3)
        a_coef = random.choice([1, 2])
        b_coef = random.choice([0, 1, 2])
        m_step = random.choice([1, 2])
        k_val = a_coef * (m_step ** 2)
        x_min = x0 + m_step

        if m_step == 1:
            L = x0 + 1
            R = L + random.choice([1, 2, 4])
        else:
            L = x0 + 1
            R = x0 + m_step + random.choice([1, 2, 3])

        if L >= R:
            continue

        def f_eval(xv):
            return Fraction(a_coef * xv + b_coef, 1) + Fraction(k_val, xv - x0)

        fL = f_eval(L)
        fR = f_eval(R)
        f_xmin = f_eval(x_min)
        if any(fr.denominator not in (1, 2, 5) for fr in (fL, fR, f_xmin)):
            continue
        if fL == fR:
            continue
        break

    cand_pts = [fL, fR]
    if L <= x_min <= R:
        cand_pts.append(f_xmin)
    min_val = min(cand_pts)
    max_val = max(cand_pts)

    num_true = random.choice([1, 2, 2, 3])
    flags = [True] * num_true + [False] * (4 - num_true)
    random.shuffle(flags)
    flag_a, flag_b, flag_c, flag_d = flags

    min_tex = fmt_num_comma(min_val)
    max_tex = fmt_num_comma(max_val)

    if flag_a:
        da_a = '\\True Giá trị nhỏ nhất của hàm số trên đoạn $[%s; %s]$ bằng $%s$' % (L, R, min_tex)
    else:
        wrong_min = min_val + random.choice([Fraction(1, 2), Fraction(1, 1)])
        if wrong_min == max_val:
            wrong_min = min_val - Fraction(1, 2)
        da_a = 'Giá trị nhỏ nhất của hàm số trên đoạn $[%s; %s]$ bằng $%s$' % (L, R, fmt_num_comma(wrong_min))

    if flag_b:
        da_b = '\\True Giá trị lớn nhất của hàm số trên đoạn $[%s; %s]$ bằng $%s$' % (L, R, max_tex)
    else:
        wrong_max = max_val + Fraction(1, 2)
        if wrong_max == min_val:
            wrong_max = max_val + 1
        da_b = 'Giá trị lớn nhất của hàm số trên đoạn $[%s; %s]$ bằng $%s$' % (L, R, fmt_num_comma(wrong_max))

    lin_tex = fmt_lin(a_coef, b_coef)
    if flag_c:
        da_c = '\\True Đồ thị của hàm số có tiệm cận đứng là $x = %s$ và tiệm cận xiên là $y = %s$' % (x0, lin_tex)
    else:
        da_c = 'Đồ thị của hàm số có tiệm cận đứng là $x = %s$ và tiệm cận xiên là $y = %s$' % (x0, fmt_lin(a_coef, b_coef + 1))

    if flag_d:
        da_d = '\\True Khi số lượng sản phẩm của lô hàng tăng vượt quá $%s$ sản phẩm thì chi phí trung bình trên một sản phẩm luôn tăng dần' % x_min
    else:
        c_false = x0 if b_coef == 0 else b_coef
        da_d = 'Khi số lượng sản phẩm của lô hàng càng lớn thì chi phí trung bình càng giảm dần về mức $%s$ triệu đồng' % c_false

    fx_tex = '%s + \\dfrac{%s}{x - %s}' % (lin_tex, k_val, x0)

    noidungcauhoi = (
        'Mỗi lô hàng của một cơ sở sản xuất có chi phí trung bình trên một sản phẩm (đơn vị: triệu đồng) '
        'phụ thuộc vào số lượng sản phẩm $x$ ($x > %s$) được mô tả bởi hàm số $f(x) = %s$.'
    ) % (x0, fx_tex)

    # Chuỗi giải chi tiết
    if L < x_min < R:
        extra_calc = 'f(%s) = %s,\\; f(%s) = %s,\\; f(%s) = %s' % (
            L, fmt_num_comma(fL), x_min, fmt_num_comma(f_xmin), R, fmt_num_comma(fR)
        )
    else:
        extra_calc = 'f(%s) = %s,\\; f(%s) = %s' % (
            L, fmt_num_comma(fL), R, fmt_num_comma(fR)
        )

    loigiai = (
        'Xét hàm số $f(x) = %s$ trên $(%s; +\\infty)$, ta có $f\'(x) = %s - \\dfrac{%s}{(x - %s)^2}$.\\\\ \n'
        'Giải $f\'(x) = 0$ ($x > %s$) $\\Leftrightarrow (x - %s)^2 = %s \\Leftrightarrow x = %s$.\\\\ \n'
        '\\textbf{a) %s.} Tính giá trị trên $[%s; %s]$: $%s$, suy ra $\\min\\limits_{[%s; %s]} f(x) = %s$.\\\\ \n'
        '\\textbf{b) %s.} Từ các giá trị trên, suy ra $\\max\\limits_{[%s; %s]} f(x) = %s$.\\\\ \n'
        '\\textbf{c) %s.} Vì $\\lim\\limits_{x \\to %s^+} f(x) = +\\infty$ nên đồ thị có tiệm cận đứng là $x = %s$.\\\\ \n'
        'Mặt khác $\\lim\\limits_{x \\to +\\infty} \\left[f(x) - (%s)\\right] = \\lim\\limits_{x \\to +\\infty} \\dfrac{%s}{x - %s} = 0$ nên tiệm cận xiên là $y = %s$.\\\\ \n'
        '\\textbf{d) %s.} Với $x > %s$ ta có $f\'(x) > 0$ và $\\lim\\limits_{x \\to +\\infty} f(x) = +\\infty$, do đó khi số lượng sản phẩm tăng vượt quá $%s$ thì chi phí trung bình luôn tăng dần (không giảm dần về một hằng số).'
    ) % (
        fx_tex, x0, a_coef, k_val, x0,
        x0, x0, m_step ** 2, x_min,
        'Đúng' if flag_a else 'Sai', L, R, extra_calc, L, R, min_tex,
        'Đúng' if flag_b else 'Sai', L, R, max_tex,
        'Đúng' if flag_c else 'Sai', x0, x0,
        lin_tex, k_val, x0, lin_tex,
        'Đúng' if flag_d else 'Sai', x_min, x_min
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(da_a) + '}\n'
        '{' + str(da_b) + '}\n'
        '{' + str(da_c) + '}\n'
        '{' + str(da_d) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

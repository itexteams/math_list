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


def bt_dang86_p3_b2_c1_ds12(self):
    def fmt_poly(coeffs):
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

    def fmt_fr_vi(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        s = ('%s' % float(fr)).rstrip('0').rstrip('.')
        return s.replace('.', ',')

    def fmt_fr_parens_vi(fr):
        s = fmt_fr_vi(fr)
        return '(%s)' % s if fr < 0 else s

    # Random hàm f(x) = a*x + b + (a*d^2)/(x - x0) = (a*x^2 + B_num*x + C_num)/(x - x0) trên đoạn [L; R] chứa đúng 1 cực trị
    while True:
        a = random.choice([1, 1, -1])
        x0 = random.choice([-3, -2, -1, 1, 1, 2, 3, 4])
        b = random.choice([-3, -2, -1, 0, 1, 2, 3])
        d = random.choice([2, 3, 3, 4])
        r = a * (d ** 2)

        branch = random.choice(['right', 'right', 'left'])
        if d == 2:
            p, q = random.choice([(1, 4), (1, 3)])
        elif d == 3:
            p, q = random.choice([(2, 9), (1, 9), (2, 6), (1, 6)])
        else:
            p, q = random.choice([(2, 8), (2, 16), (1, 8)])

        if branch == 'right':
            L = x0 + p
            R = x0 + q
            x_in = x0 + d
            x_out = x0 - d
        else:
            L = x0 - q
            R = x0 - p
            x_in = x0 - d
            x_out = x0 + d

        B_num = b - a * x0
        C_num = r - b * x0
        if B_num == 0 or C_num == 0:
            continue

        yL = Fraction(a * L * L + B_num * L + C_num, L - x0)
        yR = Fraction(a * R * R + B_num * R + C_num, R - x0)
        yC = Fraction(a * x_in * x_in + B_num * x_in + C_num, x_in - x0)

        if not (yL.denominator in (1, 2) and yR.denominator in (1, 2) and yC.denominator in (1, 2)):
            continue

        M_val = max(yL, yR, yC)
        m_val = min(yL, yR, yC)
        ans = M_val + m_val
        if ans.denominator != 1:
            continue
        ans_s = str(ans.numerator)
        if len(ans_s) > 4:
            continue
        break

    num_tex = fmt_poly([(2, a), (1, B_num), (0, C_num)])
    denom_tex = fmt_poly([(1, 1), (0, -x0)])

    # Đạo hàm: y' = (a*x^2 - 2*a*x0*x + a*x0^2 - r) / (x - x0)^2
    d_B = -2 * a * x0
    d_C = a * (x0 ** 2) - r
    dnum_tex = fmt_poly([(2, a), (1, d_B), (0, d_C)])

    if r > 0:
        deriv_split_tex = '%s - \\dfrac{%s}{(%s)^2}' % (a, r, denom_tex)
    else:
        deriv_split_tex = '%s + \\dfrac{%s}{(%s)^2}' % (a, -r, denom_tex)

    noidungcauhoi = (
        'Gọi $M$ và $m$ lần lượt là giá trị lớn nhất và giá trị nhỏ nhất của hàm số $y = \\dfrac{%s}{%s}$ trên đoạn $[%s; %s]$. '
        'Giá trị của biểu thức $M + m$ bằng bao nhiêu?\n'
        % (num_tex, denom_tex, L, R)
    )

    loigiai = (
        'Hàm số $y = \\dfrac{%s}{%s}$ liên tục trên đoạn $[%s; %s]$ (do $%s \\notin [%s; %s]$).\\\\\n'
        'Ta có $y\' = %s = \\dfrac{%s}{(%s)^2}$.\\\\\n'
        'Giải $y\' = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow \\left[\\begin{array}{l} x = %s \\in [%s; %s] \\\\ x = %s \\notin [%s; %s] \\end{array}\\right.$.\\\\\n'
        'Tính giá trị của hàm số tại hai đầu mút và điểm tới hạn trong đoạn:\\\\\n'
        '$y(%s) = %s$;\\quad $y(%s) = %s$;\\quad $y(%s) = %s$.\\\\\n'
        'Suy ra $M = \\max\\limits_{[%s; %s]} y = %s$ và $m = \\min\\limits_{[%s; %s]} y = %s$.\\\\\n'
        'Vậy $M + m = %s + %s = %s$.'
    ) % (
        num_tex, denom_tex, L, R, x0, L, R,
        deriv_split_tex, dnum_tex, denom_tex,
        dnum_tex, x_in, L, R, x_out, L, R,
        L, fmt_fr_vi(yL), x_in, fmt_fr_vi(yC), R, fmt_fr_vi(yR),
        L, R, fmt_fr_vi(M_val), L, R, fmt_fr_vi(m_val),
        fmt_fr_vi(M_val), fmt_fr_parens_vi(m_val), ans_s
    )

    dapan = ' \\shortans[0]{$%s$} ' % ans_s

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

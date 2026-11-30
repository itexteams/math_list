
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


def bt_dang30_p1_b5_c2_hh10(self):
    def fmt_lin_y(c0, c1):
        if c1 == 1:
            sy = '+ y'
        elif c1 == -1:
            sy = '- y'
        elif c1 > 0:
            sy = '+ %dy' % c1
        else:
            sy = '- %dy' % (-c1)
        return '%d %s' % (c0, sy)
    def fmt_quad_y(s_coef, p_coef):
        if s_coef == 0:
            sy = ''
        elif s_coef == 1:
            sy = '- y'
        elif s_coef == -1:
            sy = '+ y'
        elif s_coef > 0:
            sy = '- %dy' % s_coef
        else:
            sy = '+ %dy' % (-s_coef)
        if p_coef > 0:
            sp = '+ %d' % p_coef
        else:
            sp = '- %d' % (-p_coef)
        return 'y^2 %s %s = 0' % (sy, sp)
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    vec_pairs = [
        ('\\vec{a}', '\\vec{b}'),
        ('\\vec{u}', '\\vec{v}'),
        ('\\vec{m}', '\\vec{n}')
    ]
    v1, v2 = random.choice(vec_pairs)
    valid_cases = []
    for a1 in [-4, -3, -2, -1, 1, 2, 3, 4]:
        for a2 in [-4, -3, -2, -1, 1, 2, 3, 4]:
            if abs(a1) != abs(a2):
                for b1 in [1, 2, 3, 4, 5, 6]:
                    num1 = b1 * (a1 + a2)
                    den1 = a1 - a2
                    num2 = b1 * (a2 - a1)
                    den2 = a1 + a2
                    if num1 % den1 == 0 and num2 % den2 == 0:
                        r1 = num1 // den1
                        r2 = num2 // den2
                        if abs(r1) <= 12 and abs(r2) <= 12:
                            valid_cases.append((a1, a2, b1, r1, r2))
    a1, a2, b1, r1, r2 = random.choice(valid_cases)
    if dang == '1':
        goc_str = '45^\\circ'
        cos_str = '\\frac{\\sqrt{2}}{2}'
        d0 = 2 * a1 * b1
        d1 = 2 * a2
        if d0 + d1 * r1 > 0:
            y_true, y_ext = r1, r2
        else:
            y_true, y_ext = r2, r1
    else:
        goc_str = '135^\\circ'
        cos_str = '-\\frac{\\sqrt{2}}{2}'
        d0 = -2 * a1 * b1
        d1 = -2 * a2
        if d0 + d1 * r1 > 0:
            y_true, y_ext = r1, r2
        else:
            y_true, y_ext = r2, r1
    da = '$y = %d$' % y_true
    s = [
        '$y = %d$' % y_ext,
        '$y = %d$' % (-y_ext),
        '$\\left[\\begin{array}{l} y = %d \\\\ y = %d \\end{array}\\right.$' % (y_true, y_ext),
        '$\\left[\\begin{array}{l} y = %d \\\\ y = %d \\end{array}\\right.$' % (-y_true, -y_ext)
    ]
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    la2 = a1 * a1 + a2 * a2
    b1_sq = b1 * b1
    num_expr = fmt_lin_y(a1 * b1, a2)
    denom_expr = '%s \\cdot \\sqrt{%d + y^2}' % (latex(sqrt(la2)), b1_sq)
    rad_expr = '%d + %dy^2' % (2 * la2 * b1_sq, 2 * la2)
    rhs_expr = fmt_lin_y(d0, d1)
    bound_val = Rational(-d0, d1)
    ineq_op = '\\ge' if d1 > 0 else '\\le'
    quad_expr = fmt_quad_y(y_true + y_ext, y_true * y_ext)
    noidungcauhoi = 'Cho vectơ $%s(%d;%d)$. Với giá trị nào của $y$ thì vectơ $%s = (%d;y)$ tạo với vectơ $%s$ một góc $%s$?' % (
        v1, a1, a2, v2, b1, v1, goc_str
    )
    loigiai = (
        'Ta có: $\\cos\\left(%s,%s\\right) = \\frac{%s \\cdot %s}{\\left|%s\\right| \\cdot \\left|%s\\right|} = \\frac{%s}{%s}$.\\\\\n'
        'Góc giữa hai vectơ $%s$ và $%s$ bằng $%s$ suy ra $\\cos\\left(%s,%s\\right) = \\frac{%s}{%s} = %s \\quad (1)$.\\\\\n'
        '$(1) \\Leftrightarrow \\sqrt{%s} = %s \\Leftrightarrow \\begin{cases} %s \\ge 0 \\\\ %s = \\left(%s\\right)^2 \\end{cases} \\Leftrightarrow \\begin{cases} y %s %s \\\\ %s \\end{cases} \\Leftrightarrow y = %d$.'
    ) % (
        v1, v2, v1, v2, v1, v2, num_expr, denom_expr,
        v1, v2, goc_str, v1, v2, num_expr, denom_expr, cos_str,
        rad_expr, rhs_expr, rhs_expr, rad_expr, rhs_expr, ineq_op, latex(bound_val), quad_expr, y_true
    )
    da_d = ('\\True ' + str(da))
    da_s1 = str(das1)
    da_s2 = str(das2)
    da_s3 = str(das3)
    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+ 
        '\\choice \n'
        '{'+str(list_1[1])+'}\n'
        '{'+str(list_1[2])+'}\n'
        '{'+str(list_1[3])+'}\n'
        '{'+str(list_1[0])+'}\n'
        '\\loigiai{'+str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content

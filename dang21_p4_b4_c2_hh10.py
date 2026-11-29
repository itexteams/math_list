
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


def bt_dang21_p4_b4_c2_hh10(self):
    def fix_signs(s):
        while '--' in s or '- -' in s or '+-' in s or '+ -' in s:
            s = s.replace('--', '+').replace('- -', '+')
            s = s.replace('+-', '-').replace('+ -', '-')
        return s
    def fmt_term(coef, sym_str, is_first=False):
        if is_first:
            if coef == 1:
                return sym_str
            if coef == -1:
                return '-' + sym_str
            return '%s%s' % (coef, sym_str)
        if coef == 1:
            return '+ ' + sym_str
        if coef == -1:
            return '- ' + sym_str
        if coef > 0:
            return '+ %s%s' % (coef, sym_str)
        return '- %s%s' % (abs(coef), sym_str)
    def fmt_mul(val):
        r = Rational(val)
        if r < 0:
            if r.q != 1:
                return '\\left(%s\\right)' % latex(r)
            return '(%s)' % latex(r)
        return latex(r)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            xA = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
            yA = random.choice([2, 3, 4, 5])
            dir_bc = random.choice([1, -1])
            xC = xA + dir_bc * yA
            if xC != 0:
                break
        xB, yB = xA, 0
        yC = 0
        xD, yD = xC, yA
        xI = Rational(xA + xC, 2)
        yI = Rational(yA, 2)
        xAC = xC - xA
        yAC = yC - yA
        xBD = xD - xB
        yBD = yD - yB
        m = random.choice([-3, -2, 2, 3])
        n = random.choice([-4, -2, 2, 4])
        xBI = Rational(xC - xA, 2)
        yBI = Rational(yA, 2)
        xu = m * 0 + n * xBI
        yu = m * (-yA) + n * yBI
        huong_text = 'cùng hướng' if dir_bc == 1 else 'ngược hướng'
        if dir_bc == 1:
            phep_tinh_xC = '%s + %s = %s' % (xB, yA, xC)
        else:
            phep_tinh_xC = '%s - %s = %s' % (xB, yA, xC)
        t1 = fmt_term(m, '\\overrightarrow{AB}', True)
        t2 = fmt_term(n, '\\overrightarrow{BI}', False)
        bieu_thuc_u = '%s %s' % (t1, t2)
        xmin = min(0, xA, xC) - 1
        xmax = max(0, xA, xC) + 1.2
        ymin = -1
        ymax = yA + 1.2
        span = max(xmax - xmin, ymax - ymin)
        scale_val = round(min(0.85, max(0.45, 6.5 / span)), 2)
        pos_I = 'left=2pt' if dir_bc == 1 else 'right=2pt'
        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[line width=1pt, scale=%s, >=stealth]\n'
            '\\draw[->] (%s,0) -- (%s,0) node[above left] {$x$};\n'
            '\\draw[->] (0,%s) -- (0,%s) node[below right] {$y$};\n'
            '\\fill (0,0) circle (1.5pt) node[below left] {$O$};\n'
            '\\draw (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s) -- cycle;\n'
            '\\draw (%s,%s) -- (%s,%s);\n'
            '\\draw (%s,%s) -- (%s,%s);\n'
            '\\fill (%s,%s) circle (1.5pt) node[above] {$A$};\n'
            '\\fill (%s,%s) circle (1.5pt) node[below] {$B$};\n'
            '\\fill (%s,%s) circle (1.5pt) node[below] {$C$};\n'
            '\\fill (%s,%s) circle (1.5pt) node[above] {$D$};\n'
            '\\fill (%s,%s) circle (1.5pt) node[%s] {$I$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
        ) % (
            scale_val,
            xmin, xmax, ymin, ymax,
            xB, yB, xA, yA, xD, yD, xC, yC,
            xA, yA, xC, yC,
            xB, yB, xD, yD,
            xA, yA, xB, yB, xC, yC, xD, yD,
            float(xI), float(yI), pos_I
        )
        noidungcauhoi = fix_signs((
            'Trong hệ trục tọa độ $Oxy$, cho hình vuông $ABCD$ tâm $I$ và có $A(%s;%s)$. '
            'Biết điểm $B$ thuộc trục $Ox$ và $\\overrightarrow{BC}$ %s với $\\vec{i}$.\\\\\n'
            'a) Tìm tọa độ các đỉnh $B, C, D$ và tâm $I$ của hình vuông $ABCD$.\\\\\n'
            'b) Tìm tọa độ các vectơ $\\overrightarrow{AC}$ và $\\overrightarrow{BD}$.\\\\\n'
            'c) Tìm tọa độ vectơ $\\vec{u} = %s$.\n'
        ) % (xA, yA, huong_text, bieu_thuc_u))
        text_loigiai = fix_signs((
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Từ giả thiết ta xác định được hình vuông $ABCD$ trên mặt phẳng tọa độ $Oxy$ như hình vẽ trên.\\\\\n'
            'Vì $B \\in Ox$ và $AB \\perp BC$ nên $B$ là hình chiếu vuông góc của $A(%s;%s)$ lên trục $Ox$, suy ra $B(%s;0)$ và độ dài cạnh hình vuông là $AB = %s$.\\\\\n'
            'Mặt khác $BC = AB = %s$, $C \\in Ox$ và $\\overrightarrow{BC}$ %s với $\\vec{i}$ nên $x_C = %s$, suy ra $C(%s;0)$ và $D(%s;%s)$.\\\\\n'
            'Tâm $I$ là trung điểm của $AC$ nên $I\\left(%s; %s\\right)$.\n'
            '\\item Ta có $\\overrightarrow{AC} = (%s - %s; 0 - %s) = (%s; %s)$ và $\\overrightarrow{BD} = (%s - %s; %s - 0) = (%s; %s)$.\n'
            '\\item Ta có $\\overrightarrow{AB} = (0; %s)$ và $\\overrightarrow{BI} = \\left(%s; %s\\right)$.\\\\\n'
            'Khi đó $\\vec{u} = %s = \\left(%s \\cdot 0 + %s \\cdot %s; %s \\cdot %s + %s \\cdot %s\\right) = (%s; %s)$.\n'
            '\\end{enumEX}\n'
        ) % (
            xA, yA, xB, yA,
            yA, huong_text, phep_tinh_xC, xC, xD, yD,
            latex(xI), latex(yI),
            xC, xA, yA, xAC, yAC, xD, xB, yD, xBD, yBD,
            -yA, latex(xBI), latex(yBI),
            bieu_thuc_u, m, fmt_mul(n), fmt_mul(xBI), m, fmt_mul(-yA), fmt_mul(n), fmt_mul(yBI), latex(xu), latex(yu)
        ))
        loigiai = tikz_code + text_loigiai
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+
        '\\loigiai{ \n'
        +str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content

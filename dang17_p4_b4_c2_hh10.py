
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


def bt_dang17_p4_b4_c2_hh10(self):
    def fix_sign(s):
        return s.replace('--', '+').replace('- -', '+').replace('+-', '-').replace('+ -', '-')
    def int_vec_term(c, name, is_first=True):
        vec_s = "\\vec{" + name + "}"
        if is_first:
            if c == 1:
                return vec_s
            if c == -1:
                return "-" + vec_s
            return str(c) + vec_s
        if c == 1:
            return "+" + vec_s
        if c == -1:
            return "-" + vec_s
        if c > 1:
            return "+" + str(c) + vec_s
        return str(c) + vec_s
    def coef_var(c, var, is_first=True):
        if is_first:
            if c == 1:
                return var
            if c == -1:
                return "-" + var
            return str(c) + var
        if c == 1:
            return "+" + var
        if c == -1:
            return "-" + var
        if c > 1:
            return "+" + str(c) + var
        return str(c) + var
    def rat_vec_term(r, name, is_first=True):
        vec_s = "\\vec{" + name + "}"
        if is_first:
            if r == 1:
                return vec_s
            if r == -1:
                return "-" + vec_s
            if r > 0:
                return latex(r) + vec_s
            return "-" + latex(-r) + vec_s
        if r == 1:
            return "+" + vec_s
        if r == -1:
            return "-" + vec_s
        if r > 0:
            return "+" + latex(r) + vec_s
        return "-" + latex(-r) + vec_s
    lisdang=['1']
    dang=random.choice(lisdang)
    if dang=='1':
        vals_ab = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
        vals_c = [-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]
        vals_k = [-4, -3, -2, 2, 3, 4]
        xa = random.choice(vals_ab)
        yb = random.choice(vals_ab)
        xc = random.choice(vals_c)
        yc = random.choice(vals_c)
        ka = random.choice(vals_k)
        kb = random.choice(vals_k)
        str_a = int_vec_term(xa, 'i', True)
        str_b = int_vec_term(yb, 'j', True)
        str_c = int_vec_term(xc, 'i', True) + int_vec_term(yc, 'j', False)
        str_m = int_vec_term(ka, 'a', True) + int_vec_term(kb, 'b', False)
        ka_vec = int_vec_term(ka, 'a', True)
        kb_vec = int_vec_term(kb, 'b', True)
        mx = ka * xa
        my = kb * yb
        eq1 = coef_var(xa, 'x', True) + "+0=" + str(xc)
        eq2 = "0" + coef_var(yb, 'y', False) + "=" + str(yc)
        rx = Rational(xc, xa)
        ry = Rational(yc, yb)
        pt_c = rat_vec_term(rx, 'a', True) + rat_vec_term(ry, 'b', False)
        noidungcauhoi = fix_sign(
            'Trong mặt phẳng tọa độ $Oxy$ cho $\\vec{a}=%s$, $\\vec{b}=%s$, $\\vec{c}=%s$.\\\\ \n'
            'a) Tìm tọa độ của các vectơ $\\vec{a}$, $\\vec{b}$, $\\vec{c}$, $\\vec{m}=%s$. \\\\ \n'
            'b) Phân tích vectơ $\\vec{c}$ theo hai vectơ $\\vec{a}$, $\\vec{b}$. \\\\ \n'
            %(str_a, str_b, str_c, str_m)
        )
        loigiai = fix_sign(
            '\\begin{enumEX}[a)]{1} \n'
            '\\item Ta có $\\vec{a}=(%s;0)$, $\\vec{b}=(0;%s)$, $\\vec{c}=(%s;%s)$. \\\\ \n'
            'Khi đó $%s=(%s;0)$, $%s=(0;%s)$ nên $\\vec{m}=%s=(%s+0;0+%s)=(%s;%s)$. \n'
            '\\item Ta có hai vectơ $\\vec{a}$, $\\vec{b}$ không cùng phương. \\\\ \n'
            'Theo yêu cầu của đề bài ta cần tìm bộ số $x, y$ thỏa mãn $\\vec{c}=x\\vec{a}+y\\vec{b}$ \\\\ \n'
            'Suy ra $x(%s;0)+y(0;%s)=(%s;%s) \\Leftrightarrow \\begin{cases} %s \\\\ %s \\end{cases} \\Leftrightarrow \\begin{cases} x=%s \\\\ y=%s \\end{cases}$. \\\\ \n'
            'Vậy ta viết được $\\vec{c}=%s$. \n'
            '\\end{enumEX} \n'
            %(xa, yb, xc, yc, ka_vec, mx, kb_vec, my, str_m, mx, my, mx, my, xa, yb, xc, yc, eq1, eq2, latex(rx), latex(ry), pt_c)
        )
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+
        '\\loigiai{ \n'
        +str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content

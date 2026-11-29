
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


def bt_dang18_p4_b4_c2_hh10(self):
    def fix_sign(s):
        return s.replace('--', '+').replace('- -', '+').replace('+-', '-').replace('+ -', '-')
    def int_vec_term(c, name, is_first=False):
        vec_str = "\\vec{" + name + "}"
        if is_first:
            if c == 1:
                return vec_str
            if c == -1:
                return "-" + vec_str
            return str(c) + vec_str
        if c == 1:
            return "+" + vec_str
        if c == -1:
            return "-" + vec_str
        if c > 1:
            return "+" + str(c) + vec_str
        return str(c) + vec_str
    def rat_vec_term(r, name, is_first=False):
        vec_str = "\\vec{" + name + "}"
        if is_first:
            if r == 1:
                return vec_str
            if r == -1:
                return "-" + vec_str
            if r > 0:
                return latex(r) + vec_str
            return "-" + latex(-r) + vec_str
        if r == 1:
            return "+" + vec_str
        if r == -1:
            return "-" + vec_str
        if r > 0:
            return "+" + latex(r) + vec_str
        return "-" + latex(-r) + vec_str
    def rat_num_term(r, is_first=False):
        if is_first:
            if r == 0:
                return "0"
            if r > 0:
                return latex(r)
            return "-" + latex(-r)
        if r == 0:
            return "+0"
        if r > 0:
            return "+" + latex(r)
        return "-" + latex(-r)
    lisdang=['1']
    dang=random.choice(lisdang)
    if dang=='1':
        vals = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
        xa, ya = random.choice(vals), random.choice(vals)
        xb, yb = random.choice(vals), random.choice(vals)
        while xa * yb == ya * xb:
            xb, yb = random.choice(vals), random.choice(vals)
        xc, yc = random.choice(vals), random.choice(vals)
        while (xc, yc) == (xa, ya) or (xc, yc) == (xb, yb):
            xc, yc = random.choice(vals), random.choice(vals)
        ku1 = random.choice([2, 3, 4, 5])
        ka1 = random.choice(vals)
        kb1 = random.choice(vals)
        pt_a = int_vec_term(ku1, 'u', True) + int_vec_term(ka1, 'a', False) + int_vec_term(kb1, 'b', False) + "=\\vec{0}"
        ra1 = Rational(-ka1, ku1)
        rb1 = Rational(-kb1, ku1)
        rut_a = "\\vec{u}=" + rat_vec_term(ra1, 'a', True) + rat_vec_term(rb1, 'b', False)
        x1_step = rat_num_term(ra1 * xa, True) + rat_num_term(rb1 * xb, False)
        y1_step = rat_num_term(ra1 * ya, True) + rat_num_term(rb1 * yb, False)
        xu1 = ra1 * xa + rb1 * xb
        yu1 = ra1 * ya + rb1 * yb
        kq_a = "\\left(" + x1_step + ";" + y1_step + "\\right)=\\left(" + rat_num_term(xu1, True) + ";" + rat_num_term(yu1, True) + "\\right)"
        ku2 = random.choice([2, 3, 4, 5])
        ka2 = random.choice(vals)
        kb2 = random.choice(vals)
        kc2 = random.choice(vals)
        pt_b = int_vec_term(ku2, 'u', True) + int_vec_term(ka2, 'a', False) + int_vec_term(kb2, 'b', False) + "=" + int_vec_term(kc2, 'c', True)
        ra2 = Rational(-ka2, ku2)
        rb2 = Rational(-kb2, ku2)
        rc2 = Rational(kc2, ku2)
        rut_b = "\\vec{u}=" + rat_vec_term(ra2, 'a', True) + rat_vec_term(rb2, 'b', False) + rat_vec_term(rc2, 'c', False)
        x2_step = rat_num_term(ra2 * xa, True) + rat_num_term(rb2 * xb, False) + rat_num_term(rc2 * xc, False)
        y2_step = rat_num_term(ra2 * ya, True) + rat_num_term(rb2 * yb, False) + rat_num_term(rc2 * yc, False)
        xu2 = ra2 * xa + rb2 * xb + rc2 * xc
        yu2 = ra2 * ya + rb2 * yb + rc2 * yc
        kq_b = "\\left(" + x2_step + ";" + y2_step + "\\right)=\\left(" + rat_num_term(xu2, True) + ";" + rat_num_term(yu2, True) + "\\right)"
        noidungcauhoi = fix_sign(
            'Cho $\\vec{a}=(%s;%s)$; $\\vec{b}=(%s;%s)$; $\\vec{c}=(%s;%s)$. Tìm tọa độ của vectơ $\\vec{u}$ biết:\\\\ \n'
            'a) $%s$ \\\\ \n'
            'b) $%s$ \\\\ \n'
            %(xa, ya, xb, yb, xc, yc, pt_a, pt_b)
        )
        loigiai = fix_sign(
            '\\begin{enumEX}[a)]{1} \n'
            '\\item Ta có $%s \\Leftrightarrow %s$ suy ra $\\vec{u}=%s$. \n'
            '\\item Ta có $%s \\Leftrightarrow %s$. \n'
            'Suy ra $\\vec{u}=%s$. \n'
            '\\end{enumEX} \n'
            %(pt_a, rut_a, kq_a, pt_b, rut_b, kq_b)
        )
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+
        '\\loigiai{ \n'
        +str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content

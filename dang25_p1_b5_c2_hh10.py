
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


def bt_dang25_p1_b5_c2_hh10(self):
    from sympy import Rational, latex
    def fmt_mono(coef, var_str, leading=True):
        if coef == 0:
            return '0' if leading else ''
        if leading:
            if coef == 1:
                return var_str
            if coef == -1:
                return '-' + var_str
            return '%s%s' % (latex(coef), var_str)
        else:
            if coef == 1:
                return '+ ' + var_str
            if coef == -1:
                return '- ' + var_str
            if coef > 0:
                return '+ %s%s' % (latex(coef), var_str)
            return '- %s%s' % (latex(-coef), var_str)
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    quad_list = [
        ('A', 'B', 'C', 'D', 'K'),
        ('M', 'N', 'P', 'Q', 'I'),
        ('E', 'F', 'G', 'H', 'K')
    ]
    P1, P2, P3, P4, K = random.choice(quad_list)
    canh_chu = random.choice(['a', 'x'])
    sq_var = '%s^2' % canh_chu
    config_list = [
        (2, 2, 3),
        (2, 4, 3),
        (2, 2, 6),
        (1, 2, 2),
        (1, 3, 4),
        (3, 2, 4)
    ]
    r, m, n = random.choice(config_list)
    goc = random.choice([60, 120])
    cos_val = Rational(1, 2) if goc == 60 else Rational(-1, 2)
    alpha = Rational(r, r + 1)
    v_12 = '\\overrightarrow{%s%s}' % (P1, P2)
    v_14 = '\\overrightarrow{%s%s}' % (P1, P4)
    v_13 = '\\overrightarrow{%s%s}' % (P1, P3)
    v_24 = '\\overrightarrow{%s%s}' % (P2, P4)
    v_2k = '\\overrightarrow{%s%s}' % (P2, K)
    v_1k = '\\overrightarrow{%s%s}' % (P1, K)
    v_4k = '\\overrightarrow{%s%s}' % (P4, K)
    rhs_k = v_4k if r == 1 else '%d%s' % (r, v_4k)
    ab_str = '%d%s' % (m, canh_chu)
    ad_str = '%d%s' % (n, canh_chu)
    alpha_ad = fmt_mono(alpha, v_14, leading=False)
    if dang == '1':
        vec_target = v_13
        vec_exp = '%s + %s' % (v_12, v_14)
        c_12 = Rational(-1, 1)
        c_14 = alpha
        c_dot = alpha - 1
    else:
        vec_target = v_24
        vec_exp = '-%s + %s' % (v_12, v_14)
        c_12 = Rational(1, 1)
        c_14 = alpha
        c_dot = -(alpha + 1)
    val1 = c_12 * (m ** 2)
    val2 = c_14 * (n ** 2)
    val3 = c_dot * m * n * cos_val
    ans = val1 + val2 + val3
    da = '$%s$' % fmt_mono(ans, sq_var, leading=True)
    cand_vals = [0, -ans, ans + 2, ans - 2, ans + 5, ans - 5, m * n, -m * n, m ** 2 + n ** 2]
    s = []
    for v in cand_vals:
        if v != ans:
            opt = '$%s$' % fmt_mono(v, sq_var, leading=True)
            if opt not in s:
                s.append(opt)
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    noidungcauhoi = 'Cho hình bình hành $%s%s%s%s$ có $%s%s = %s$, $%s%s = %s$, $\\widehat{%s%s%s} = %d^\\circ$. Điểm $%s$ thuộc $%s%s$ thỏa mãn $%s = -%s$. Tính tích vô hướng $%s \\cdot %s$.' % (
        P1, P2, P3, P4, P1, P2, ab_str, P1, P4, ad_str, P2, P1, P4, goc, K, P1, P4, v_1k, rhs_k, v_2k, vec_target
    )
    t1_alg = fmt_mono(c_12, '%s%s^2' % (P1, P2), leading=True)
    t2_alg = fmt_mono(c_14, '%s%s^2' % (P1, P4), leading=False)
    t3_alg = fmt_mono(c_dot, '%s \\cdot %s' % (v_12, v_14), leading=False)
    t1_num = fmt_mono(val1, sq_var, leading=True)
    t2_num = '+ %s \\cdot %d%s' % (latex(c_14), n ** 2, sq_var)
    if c_dot < 0:
        t3_num = '- %s \\cdot %s \\cdot %s \\cdot \\cos %d^\\circ' % (latex(-c_dot), ab_str, ad_str, goc)
    else:
        t3_num = '+ %s \\cdot %s \\cdot %s \\cdot \\cos %d^\\circ' % (latex(c_dot), ab_str, ad_str, goc)
    loigiai = (
        'Từ giả thiết $%s = -%s \\Rightarrow %s = %s%s$.\\\\\n'
        'Ta có $%s = -%s %s$; $%s = %s$.\\\\\n'
        'Khi đó $%s \\cdot %s = \\left(-%s %s\\right)\\left(%s\\right) = %s %s %s$.\\\\\n'
        '$%s \\cdot %s = %s %s %s = %s$.'
    ) % (
        v_1k, rhs_k, v_1k, latex(alpha), v_14,
        v_2k, v_12, alpha_ad, vec_target, vec_exp,
        v_2k, vec_target, v_12, alpha_ad, vec_exp, t1_alg, t2_alg, t3_alg,
        v_2k, vec_target, t1_num, t2_num, t3_num, fmt_mono(ans, sq_var, leading=True)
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

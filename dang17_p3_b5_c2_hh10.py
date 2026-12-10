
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


def bt_dang17_p3_b5_c2_hh10(self):
    def fmt_coef_vec(k, v):
        if k == 1:
            return '\\overrightarrow{%s}' % v
        return '%d\\overrightarrow{%s}' % (k, v)
    def fmt_coef_pair(k, p):
        if k == 1:
            return '\\overrightarrow{MI}+\\overrightarrow{I%s}' % p
        return '%d(\\overrightarrow{MI}+\\overrightarrow{I%s})' % (k, p)
    def fmt_var_minus_rat(var_str, val):
        if val == 0:
            return var_str
        if val > 0:
            return '%s-%s' % (var_str, latex(val))
        return '%s+%s' % (var_str, latex(-val))
    def fmt_val_paren(val):
        if val < 0:
            return '\\left(%s\\right)' % latex(val)
        return latex(val)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            k1 = randint(1, 2)
            k2 = randint(1, 4)
            k3 = randint(1, 4)
            K = k1 + k2 + k3
            xa, ya = randint(-5, 5), randint(-5, 5)
            xb, yb = randint(-5, 5), randint(-5, 5)
            xc, yc = randint(-5, 5), randint(-5, 5)
            if (xb - xa) * (yc - ya) - (yb - ya) * (xc - xa) == 0:
                continue
            sx = k1 * xa + k2 * xb + k3 * xc
            sy = k1 * ya + k2 * yb + k3 * yc
            if sx == 0 or sy == 0:
                continue
            xi = Rational(sx, K)
            yi = Rational(sy, K)
            loai_pg = random.choice([1, 2])
            if loai_pg == 1:
                a_val = (xi + yi) / 2
                b_val = a_val
            else:
                a_val = (xi - yi) / 2
                b_val = -a_val
            if a_val == 0:
                continue
            den = a_val.q
            if den > 6:
                continue
            lim = max(1, 12 // den)
            m1 = randint(1, lim)
            m2 = random.choice([i for i in range(-lim, lim + 1) if i != 0])
            p = m1 * den
            q = m2 * den
            s_val = p * a_val + q * b_val
            if s_val != 0 and -999 <= s_val <= 999:
                kq = int(s_val)
                break
        vec_M = '%s+%s+%s' % (fmt_coef_vec(k1, 'MA'), fmt_coef_vec(k2, 'MB'), fmt_coef_vec(k3, 'MC'))
        vec_I = '%s+%s+%s' % (fmt_coef_vec(k1, 'IA'), fmt_coef_vec(k2, 'IB'), fmt_coef_vec(k3, 'IC'))
        vec_expand = '%s+%s+%s' % (fmt_coef_pair(k1, 'A'), fmt_coef_pair(k2, 'B'), fmt_coef_pair(k3, 'C'))
        p_str = 'a' if p == 1 else '%da' % p
        if q == 1:
            q_str = '+b'
        elif q == -1:
            q_str = '-b'
        elif q > 0:
            q_str = '+%db' % q
        else:
            q_str = '-%db' % (-q)
        s_expr = p_str + q_str
        s_sub1 = fmt_val_paren(a_val) if p == 1 else '%d\\cdot%s' % (p, fmt_val_paren(a_val))
        if q == 1:
            s_sub2 = '+%s' % fmt_val_paren(b_val)
        elif q == -1:
            s_sub2 = '-%s' % fmt_val_paren(b_val)
        elif q > 0:
            s_sub2 = '+%d\\cdot%s' % (q, fmt_val_paren(b_val))
        else:
            s_sub2 = '-%d\\cdot%s' % (-q, fmt_val_paren(b_val))
        s_sub = s_sub1 + s_sub2
        if loai_pg == 1:
            ten_pg = 'thứ nhất'
            pt_pg = 'y=x'
            m_coord = 'M(a;a)'
            b_rel = 'b=a'
            p_coord = 'P(1;1)'
            v_coord = '(1;1)'
            imx = fmt_var_minus_rat('a', xi)
            imy = fmt_var_minus_rat('a', yi)
            dot_eq = '1\\cdot\\left(%s\\right)+1\\cdot\\left(%s\\right)=0 \\Leftrightarrow 2a=%s \\Leftrightarrow a=%s \\Rightarrow b=%s' % (imx, imy, latex(xi + yi), latex(a_val), latex(b_val))
        else:
            ten_pg = 'thứ hai'
            pt_pg = 'y=-x'
            m_coord = 'M(a;-a)'
            b_rel = 'b=-a'
            p_coord = 'P(-1;1)'
            v_coord = '(-1;1)'
            imx = fmt_var_minus_rat('a', xi)
            imy = fmt_var_minus_rat('-a', yi)
            dot_eq = '-1\\cdot\\left(%s\\right)+1\\cdot\\left(%s\\right)=0 \\Leftrightarrow -2a=%s \\Leftrightarrow a=%s \\Rightarrow b=%s' % (imx, imy, latex(yi - xi), latex(a_val), latex(b_val))
        noidungcauhoi = (
            'Trong mặt phẳng với hệ tọa độ $Oxy$ cho các điểm $A(%d;%d)$, $B(%d;%d)$, $C(%d;%d)$. Điểm $M(a;b)$ thuộc đường phân giác %s của hệ tọa độ $Oxy$ sao cho $\\left|%s\\right|$ nhỏ nhất. Khi đó giá trị biểu thức $S=%s$ bằng bao nhiêu?'
        ) % (xa, ya, xb, yb, xc, yc, ten_pg, vec_M, s_expr)
        loigiai = (
            'Gọi $I(x;y)$ sao cho $%s=\\vec{0}$. \\\\ '
            'Ta có: $%s=(%d-%dx;%d-%dy) \\Leftrightarrow \\begin{cases} %d-%dx=0 \\\\ %d-%dy=0 \\end{cases} \\Leftrightarrow \\begin{cases} x=%s \\\\ y=%s \\end{cases}$ suy ra $I\\left(%s;%s\\right)$. \\\\ '
            'Ta có $\\left|%s\\right|=\\left|%s\\right|=%d\\left|\\overrightarrow{MI}\\right|=%dMI$. \\\\ '
            'Đường phân giác %s của hệ tọa độ $Oxy$ có phương trình $%s$. \\\\ '
            'Điểm $M(a;b)$ thuộc đường phân giác %s của hệ tọa độ $Oxy$ nên có tọa độ dạng $%s$ trong đó $%s$. \\\\ '
            'Ta có $\\left|%s\\right|$ nhỏ nhất khi và chỉ khi $MI$ nhỏ nhất khi và chỉ khi $M$ là hình chiếu của $I\\left(%s;%s\\right)$ lên đường phân giác %s của hệ tọa độ $Oxy$. \\\\ '
            'Khi đó: $\\overrightarrow{IM}\\perp\\vec{v}$ trong đó $%s$ thuộc đường phân giác %s của hệ tọa độ $Oxy$ và $\\vec{v}=\\overrightarrow{OP}=%s$. \\\\ '
            'Ta có $I\\left(%s;%s\\right)$, $%s \\Rightarrow \\overrightarrow{IM}=\\left(%s;%s\\right)$. \\\\ '
            'Do đó: $\\overrightarrow{IM}\\perp\\vec{v} \\Leftrightarrow \\overrightarrow{IM}\\cdot\\vec{v}=0 \\Leftrightarrow %s$. \\\\ '
            'Vậy $S=%s=%d$.'
        ) % (
            vec_I,
            vec_I, sx, K, sy, K, sx, K, sy, K, latex(xi), latex(yi), latex(xi), latex(yi),
            vec_M, vec_expand, K, K,
            ten_pg, pt_pg,
            ten_pg, m_coord, b_rel,
            vec_M, latex(xi), latex(yi), ten_pg,
            p_coord, ten_pg, v_coord,
            latex(xi), latex(yi), m_coord, imx, imy,
            dot_eq,
            s_sub, kq
        )
        loigiai = loigiai.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
        dapan = '\\shortans[0]{$%s$}\n' % (latex(kq))
    content = ('\\begin{minipage}{\\textwidth} \n'
    '\\begin{ex}\n'+ str(noidungcauhoi)+str(dapan)+
    '\\loigiai{ \n' +str(loigiai)+'}\n'
    '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac','\\dfrac')
    return content

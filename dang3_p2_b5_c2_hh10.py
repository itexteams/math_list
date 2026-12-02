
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


def bt_dang3_p2_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('+-', '-').replace('- -', '+ ')
    def fmt_rat(r):
        r = Rational(r)
        if r.q == 1:
            return str(r.p)
        if r < 0:
            return r'-\dfrac{%d}{%d}' % (abs(r.p), r.q)
        return r'\dfrac{%d}{%d}' % (r.p, r.q)
    def fmt_dot_step(u1, u2, v1, v2):
        p1 = r'%d\cdot(%d)' % (u1, v1) if v1 < 0 else r'%d\cdot %d' % (u1, v1)
        if u2 > 0:
            p2 = r'+%d\cdot(%d)' % (u2, v2) if v2 < 0 else r'+%d\cdot %d' % (u2, v2)
        else:
            p2 = r'-%d\cdot(%d)' % (abs(u2), v2) if v2 < 0 else r'-%d\cdot %d' % (abs(u2), v2)
        return p1 + p2
    def fmt_lin_eq(c1, c2, rhs):
        t1 = 'x' if c1 == 1 else ('-x' if c1 == -1 else '%dx' % c1)
        if c2 == 1:
            t2 = '+y'
        elif c2 == -1:
            t2 = '-y'
        elif c2 > 0:
            t2 = '+%dy' % c2
        else:
            t2 = '-%dy' % abs(c2)
        return '%s%s=%d' % (t1, t2, rhs)
    vals = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
    r_vals = [-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]
    while True:
        a1, a2, b1, b2 = [random.choice(vals) for _ in range(4)]
        k_b = random.choice([2, 3])
        det = a1 * b2 - a2 * b1
        if not (2 <= abs(det) <= 15):
            continue
        if a1 == b1 or a2 == b2:
            continue
        if a1 + b1 == 0 or a2 + b2 == 0:
            continue
        if k_b * a1 - b1 == 0 or k_b * a2 - b2 == 0:
            continue
        r1, r2 = random.choice(r_vals), random.choice(r_vals)
        dx = Rational(r1 * b2 - a2 * r2, det)
        dy = Rational(a1 * r2 - r1 * b1, det)
        if dx != 0 and dy != 0:
            break
    noidungcauhoi = r'Trong mặt phẳng tọa độ $Oxy$, cho các vectơ $\vec{a}=(%d;%d)$, $\vec{b}=(%d;%d)$. Xét tính đúng sai của các khẳng định sau:' % (a1, a2, b1, b2)
    u1a, u2a = a1 - b1, a2 - b2
    val_a = a1 * u1a + a2 * u2a
    wrong_a = random.choice([v for v in [val_a + 2, val_a - 2, val_a + 4, val_a - 6, -val_a, a1 * u1a - a2 * u2a] if v != val_a])
    nb_da_1_d = fix_signs(r'\True $\vec{a}\left(\vec{a}-\vec{b}\right)=%d$' % val_a)
    nb_da_1_s = fix_signs(r'$\vec{a}\left(\vec{a}-\vec{b}\right)=%d$' % wrong_a)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    lg_nb_body = fix_signs(r'Ta có $\vec{a}-\vec{b}=(%d;%d)\Rightarrow \vec{a}\left(\vec{a}-\vec{b}\right)=%s=%d$.' % (u1a, u2a, fmt_dot_step(a1, a2, u1a, u2a), val_a))
    u1b, u2b = a1 + b1, a2 + b2
    v1b, v2b = k_b * a1 - b1, k_b * a2 - b2
    val_b = u1b * v1b + u2b * v2b
    wrong_b = random.choice([v for v in [val_b + 2, val_b - 2, val_b + 4, val_b - 4, -val_b, u1b * v1b - u2b * v2b] if v != val_b])
    th_da_1_d = fix_signs(r'\True $\left(\vec{a}+\vec{b}\right)\left(%d\vec{a}-\vec{b}\right)=%d$' % (k_b, val_b))
    th_da_1_s = fix_signs(r'$\left(\vec{a}+\vec{b}\right)\left(%d\vec{a}-\vec{b}\right)=%d$' % (k_b, wrong_b))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    lg_th_body = fix_signs(r'Ta có $\vec{a}+\vec{b}=(%d;%d)$; $%d\vec{a}-\vec{b}=(%d;%d)\Rightarrow \left(\vec{a}+\vec{b}\right)\left(%d\vec{a}-\vec{b}\right)=%s=%d$.' % (u1b, u2b, k_b, v1b, v2b, k_b, fmt_dot_step(u1b, u2b, v1b, v2b), val_b))
    c2 = random.choice([-3, -2, -1, 1, 2, 3])
    if c2 == 1:
        c_expr = r'm\vec{i}+\vec{j}'
    elif c2 == -1:
        c_expr = r'm\vec{i}-\vec{j}'
    elif c2 > 1:
        c_expr = r'm\vec{i}+%d\vec{j}' % c2
    else:
        c_expr = r'm\vec{i}-%d\vec{j}' % abs(c2)
    m_val = Rational(-a2 * c2, a1)
    wrong_m = random.choice([v for v in [-m_val, Rational(a1, a2 * c2), Rational(-a1, a2 * c2), m_val + 1, m_val - 1] if v != m_val])
    m_term = 'm' if a1 == 1 else ('-m' if a1 == -1 else '%dm' % a1)
    if a2 > 0:
        c_term = r'+%d\cdot(%d)' % (a2, c2) if c2 < 0 else r'+%d\cdot %d' % (a2, c2)
    else:
        c_term = r'-%d\cdot(%d)' % (abs(a2), c2) if c2 < 0 else r'-%d\cdot %d' % (abs(a2), c2)
    vd_da_1_d = fix_signs(r'\True Vectơ $\vec{c}=%s$ vuông góc với $\vec{a}$ khi $m=%s$' % (c_expr, fmt_rat(m_val)))
    vd_da_1_s = fix_signs(r'Vectơ $\vec{c}=%s$ vuông góc với $\vec{a}$ khi $m=%s$' % (c_expr, fmt_rat(wrong_m)))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    lg_vd_body = fix_signs(r'Ta có $\vec{c}=(m;%d)$, mà do $\vec{c}\perp\vec{a}$ nên $\vec{a}\cdot\vec{c}=0\Rightarrow %s%s=0\Rightarrow m=%s$.' % (c2, m_term, c_term, fmt_rat(m_val)))
    wx, wy = random.choice([pt for pt in [(-dx, dy), (dx, -dy), (-dx, -dy), (dy, dx), (dx + 1, dy), (dx, dy - 1)] if pt != (dx, dy)])
    vdc_da_1_d = fix_signs(r'\True Tọa độ vectơ $\vec{d}$ sao cho $\vec{a}\cdot\vec{d}=%d$, $\vec{b}\cdot\vec{d}=%d$ bằng $\left(%s;%s\right)$' % (r1, r2, fmt_rat(dx), fmt_rat(dy)))
    vdc_da_1_s = fix_signs(r'Tọa độ vectơ $\vec{d}$ sao cho $\vec{a}\cdot\vec{d}=%d$, $\vec{b}\cdot\vec{d}=%d$ bằng $\left(%s;%s\right)$' % (r1, r2, fmt_rat(wx), fmt_rat(wy)))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    eq1 = fmt_lin_eq(a1, a2, r1)
    eq2 = fmt_lin_eq(b1, b2, r2)
    lg_vdc_body = fix_signs(r'Gọi $\vec{d}=(x;y)$ nên ta có: $\begin{cases}\vec{a}\cdot\vec{d}=%d\\\vec{b}\cdot\vec{d}=%d\end{cases}\Leftrightarrow\begin{cases}%s\\%s\end{cases}\Leftrightarrow\begin{cases}x=%s\\y=%s\end{cases}\Rightarrow \vec{d}=\left(%s;%s\right)$.' % (r1, r2, eq1, eq2, fmt_rat(dx), fmt_rat(dy), fmt_rat(dx), fmt_rat(dy)))
    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)
    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        true_count = count_true_answers(answers)
        if 1 <= true_count <= 3:
            break
    loigiai_nb_1 = ('Đúng. ' if '\\True' in nb_da_1 else 'Sai. ') + lg_nb_body
    loigiai_th_1 = ('Đúng. ' if '\\True' in th_da_1 else 'Sai. ') + lg_th_body
    loigiai_vd_1 = ('Đúng. ' if '\\True' in vd_da_1 else 'Sai. ') + lg_vd_body
    loigiai_vdc_1 = ('Đúng. ' if '\\True' in vdc_da_1 else 'Sai. ') + lg_vdc_body
    list_nb_1 = [nb_da_1]
    list_nb_2 = [loigiai_nb_1]
    list_th_1 = [th_da_1]
    list_th_2 = [loigiai_th_1]
    list_vd_1 = [vd_da_1]
    list_vd_2 = [loigiai_vd_1]
    list_vdc_1 = [vdc_da_1]
    list_vdc_2 = [loigiai_vdc_1]
    combined_nb = list(zip(list_nb_1, list_nb_2))
    combined_th = list(zip(list_th_1, list_th_2))
    combined_vd = list(zip(list_vd_1, list_vd_2))
    combined_vdc = list(zip(list_vdc_1, list_vdc_2))
    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)
    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)
    content = ('\\begin{minipage}{\\textwidth} \n'
    '\\begin{ex}\n'+ str(noidungcauhoi)+ '\\choiceTFn \n'
    '{'+str(shuffled_answers_nb[0])+'}\n'
    '{'+str(shuffled_answers_th[0])+'}\n'
    '{'+str(shuffled_answers_vd[0])+'}\n'
    '{'+str(shuffled_answers_vdc[0])+'}\n'
    '\\loigiai{ \n'
    '\\begin{enumEX}[a)]{1} \n'
    '\\item '+str(shuffled_solutions_nb[0])+'\n'
    '\\item '+str(shuffled_solutions_th[0])+'\n'
    '\\item '+str(shuffled_solutions_vd[0])+'\n'
    '\\item '+str(shuffled_solutions_vdc[0])+'\n'
    '\\end{enumEX}} \n'
    '\\end{ex}\n \\end{minipage} \n\n')
    return content

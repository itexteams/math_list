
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


def bt_dang15_p2_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('+-', '-').replace('- -', '+ ')
    def fmt_rat(r):
        r = Rational(r)
        if r.q == 1:
            return str(r.p)
        if r < 0:
            return r'-\dfrac{%d}{%d}' % (abs(r.p), r.q)
        return r'\dfrac{%d}{%d}' % (r.p, r.q)
    def fmt_sq(v):
        return '(%d)^2' % v if v < 0 else '%d^2' % v
    def fmt_dot_step(u1, u2, v1, v2):
        p1 = r'%d\cdot(%d)' % (u1, v1) if v1 < 0 else r'%d\cdot %d' % (u1, v1)
        if u2 > 0:
            p2 = r'+%d\cdot(%d)' % (u2, v2) if v2 < 0 else r'+%d\cdot %d' % (u2, v2)
        else:
            p2 = r'-%d\cdot(%d)' % (abs(u2), v2) if v2 < 0 else r'-%d\cdot %d' % (abs(u2), v2)
        return p1 + p2
    a_vals = [-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]
    while True:
        a1 = random.choice(a_vals)
        a2 = random.choice(a_vals)
        if abs(a1) != abs(a2):
            break
    ang_ab = random.choice([45, 135])
    if ang_ab == 135:
        b1, b2 = random.choice([(-a1 + a2, -a1 - a2), (-a1 - a2, a1 - a2)])
        cos_ab_tex = r'-\dfrac{\sqrt{2}}{2}'
    else:
        b1, b2 = random.choice([(a1 - a2, a1 + a2), (a1 + a2, -a1 + a2)])
        cos_ab_tex = r'\dfrac{\sqrt{2}}{2}'
    c1, c2 = 1, 1
    noidungcauhoi = r'Trong mặt phẳng tọa độ $Oxy$, cho các vectơ $\vec{a}=(%d;%d)$, $\vec{b}=(%d;%d)$, $\vec{c}=(1;1)$. Xét tính đúng sai của các khẳng định sau:' % (a1, a2, b1, b2)
    val_a = a1 * b1 + a2 * b2
    wrong_a = random.choice([v for v in [-val_a, val_a + 2, val_a - 2, a1 * b1 - a2 * b2, a1 * b2 + a2 * b1] if v != val_a])
    nb_da_1_d = fix_signs(r'\True $\vec{a}\cdot\vec{b}=%d$' % val_a)
    nb_da_1_s = fix_signs(r'$\vec{a}\cdot\vec{b}=%d$' % wrong_a)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    lg_nb_body = fix_signs(r'Ta có $\vec{a}\cdot\vec{b}=%s=%d$.' % (fmt_dot_step(a1, a2, b1, b2), val_a))
    wrong_ang_ab = random.choice([ang for ang in [15, 30, 45, 60, 120, 135, 150] if ang != ang_ab])
    th_da_1_d = fix_signs(r'\True $\left(\vec{a},\vec{b}\right)=%d^\circ$' % ang_ab)
    th_da_1_s = fix_signs(r'$\left(\vec{a},\vec{b}\right)=%d^\circ$' % wrong_ang_ab)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    lg_th_body = fix_signs(r'Ta có $\cos\left(\vec{a},\vec{b}\right)=\dfrac{\vec{a}\cdot\vec{b}}{\left|\vec{a}\right|\cdot\left|\vec{b}\right|}=\dfrac{%s}{\sqrt{%s+%s}\cdot\sqrt{%s+%s}}=%s\Rightarrow\left(\vec{a},\vec{b}\right)=%d^\circ$.' % (fmt_dot_step(a1, a2, b1, b2), fmt_sq(a1), fmt_sq(a2), fmt_sq(b1), fmt_sq(b2), cos_ab_tex, ang_ab))
    cos_ac_sym = sp.radsimp(Rational(a1 * c1 + a2 * c2, 1) / sp.sqrt((a1**2 + a2**2) * (c1**2 + c2**2)))
    cos_ac_tex = latex(cos_ac_sym).replace(r'\frac', r'\dfrac')
    ang_ac = math.degrees(math.acos((a1 * c1 + a2 * c2) / math.sqrt((a1**2 + a2**2) * (c1**2 + c2**2))))
    ang_ac_str = ('%.4f' % ang_ac).replace('.', ',')
    ang_ac_wrong_pool = [ang for ang in [180 - ang_ac, abs(90 - ang_ac), ang_ac + 10, ang_ac - 10, ang_ac + 15, ang_ac - 15] if 1 < ang < 179 and abs(ang - ang_ac) > 1]
    ang_ac_wrong_str = ('%.4f' % random.choice(ang_ac_wrong_pool)).replace('.', ',')
    vd_da_1_d = fix_signs(r'\True $\left(\vec{a},\vec{c}\right)\approx %s^\circ$' % ang_ac_str)
    vd_da_1_s = fix_signs(r'$\left(\vec{a},\vec{c}\right)\approx %s^\circ$' % ang_ac_wrong_str)
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    lg_vd_body = fix_signs(r'Ta có $\cos\left(\vec{a},\vec{c}\right)=\dfrac{\vec{a}\cdot\vec{c}}{\left|\vec{a}\right|\cdot\left|\vec{c}\right|}=\dfrac{%s}{\sqrt{%s+%s}\cdot\sqrt{1^2+1^2}}=%s\Rightarrow\left(\vec{a},\vec{c}\right)\approx %s^\circ$.' % (fmt_dot_step(a1, a2, c1, c2), fmt_sq(a1), fmt_sq(a2), cos_ac_tex, ang_ac_str))
    q_vals = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
    while True:
        p1 = random.choice([1, 2, 3, 4])
        p2 = random.choice([1, 2, 3, 4])
        q1 = random.choice(q_vals)
        q2 = random.choice(q_vals)
        if p1 != p2 and p1 * q2 != p2 * q1 and (q1 + q2) % (p1 + p2) == 0:
            break
    ang_d = random.choice([45, 135])
    d1_expr = p1 * x + q1
    d2_expr = p2 * x + q2
    sum_expr = expand(d1_expr + d2_expr)
    sq_sum_expr = expand(d1_expr**2 + d2_expr**2)
    rhs_sq_expr = expand(sum_expr**2)
    quad_expr = expand(rhs_sq_expr - sq_sum_expr)
    x0 = -(q1 + q2) // (p1 + p2)
    r1 = Rational(-q1, p1)
    r2 = Rational(-q2, p2)
    if ang_d == 45:
        cos_d_tex = r'\dfrac{\sqrt{2}}{2}'
        rad_sign = ''
        ineq_tex = r'x\ge %d' % x0
        x_ans = max(r1, r2)
        r_rej = min(r1, r2)
    else:
        cos_d_tex = r'-\dfrac{\sqrt{2}}{2}'
        rad_sign = '-'
        ineq_tex = r'x\le %d' % x0
        x_ans = min(r1, r2)
        r_rej = max(r1, r2)
    wrong_x = random.choice([v for v in [r_rej, -x_ans, x_ans + 1, x_ans - 1] if v != x_ans])
    d1_tex = latex(d1_expr)
    d2_tex = latex(d2_expr)
    sum_tex = latex(sum_expr)
    sq_sum_tex = latex(sq_sum_expr)
    rhs_sq_tex = latex(rhs_sq_expr)
    quad_tex = latex(quad_expr)
    vdc_da_1_d = fix_signs(r'\True Để $\vec{d}=(%s)\vec{i}+(%s)\vec{j}$ tạo với vectơ $\vec{c}$ một góc $%d^\circ$ thì $x=%s$' % (d1_tex, d2_tex, ang_d, fmt_rat(x_ans)))
    vdc_da_1_s = fix_signs(r'Để $\vec{d}=(%s)\vec{i}+(%s)\vec{j}$ tạo với vectơ $\vec{c}$ một góc $%d^\circ$ thì $x=%s$' % (d1_tex, d2_tex, ang_d, fmt_rat(wrong_x)))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    lg_vdc_body = fix_signs(r'Ta có $\vec{d}=(%s;%s)$ tạo với $\vec{c}=(1;1)$ một góc $%d^\circ$ nên:\\ $\cos\left(\vec{d},\vec{c}\right)=\dfrac{\vec{d}\cdot\vec{c}}{\left|\vec{d}\right|\cdot\left|\vec{c}\right|}=\dfrac{%s+%s}{\sqrt{2}\cdot\sqrt{(%s)^2+(%s)^2}}=\cos %d^\circ$\\ $\Leftrightarrow\dfrac{%s}{\sqrt{2}\cdot\sqrt{%s}}=%s\Leftrightarrow %s=%s\sqrt{%s}$\\ $\Leftrightarrow\begin{cases}%s\\%s=%s\end{cases}\Leftrightarrow\begin{cases}%s\\%s=0\end{cases}\Leftrightarrow x=%s$.' % (d1_tex, d2_tex, ang_d, d1_tex, d2_tex, d1_tex, d2_tex, ang_d, sum_tex, sq_sum_tex, cos_d_tex, sum_tex, rad_sign, sq_sum_tex, ineq_tex, sq_sum_tex, rhs_sq_tex, ineq_tex, quad_tex, fmt_rat(x_ans)))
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

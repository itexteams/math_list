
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


def bt_dang7_p2_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('+-', '-').replace('- -', '+ ')
    def fmt_side(k):
        return 'a' if k == 1 else '%da' % k
    def fmt_diag(k):
        return r'a\sqrt{2}' if k == 1 else r'%da\sqrt{2}' % k
    def fmt_half_diag(k):
        if k % 2 == 0:
            return fmt_diag(k // 2)
        return r'\dfrac{a\sqrt{2}}{2}' if k == 1 else r'\dfrac{%da\sqrt{2}}{2}' % k
    def fmt_a2(val):
        if val == 0:
            return '0'
        sign = '-' if val < 0 else ''
        v = abs(val)
        if v.q == 1:
            return sign + ('a^2' if v.p == 1 else '%da^2' % v.p)
        return sign + (r'\dfrac{a^2}{%d}' % v.q if v.p == 1 else r'\dfrac{%da^2}{%d}' % (v.p, v.q))
    symmetries = [
        ('A', 'B', 'C', 'D'),
        ('B', 'C', 'D', 'A'),
        ('C', 'D', 'A', 'B'),
        ('D', 'A', 'B', 'C'),
        ('A', 'D', 'C', 'B'),
        ('D', 'C', 'B', 'A'),
        ('C', 'B', 'A', 'D'),
        ('B', 'A', 'D', 'C')
    ]
    k = random.choice([1, 2, 3, 4])
    side_str = fmt_side(k)
    diag_str = fmt_diag(k)
    half_diag_str = fmt_half_diag(k)
    noidungcauhoi = r'Cho hình vuông $ABCD$ tâm $O$ cạnh bằng $%s$. Xét tính đúng sai của các khẳng định sau:' % (side_str,)
    P1, Q1, R1, S1 = random.choice(symmetries)
    same_dir = random.choice([True, False])
    v1a = P1 + Q1
    if same_dir:
        v2a = S1 + R1
        dir_a = 'cùng hướng'
        ang_a = '0'
        val_a = Rational(k**2)
        wrong_a = random.choice([Rational(2 * k**2), Rational(-k**2), Rational(k**2, 2)])
    else:
        v2a = R1 + S1
        dir_a = 'ngược hướng'
        ang_a = '180'
        val_a = Rational(-k**2)
        wrong_a = random.choice([Rational(k**2), Rational(-2 * k**2), Rational(-k**2, 2)])
    nb_da_1_d = fix_signs(r'\True $\overrightarrow{%s}\cdot\overrightarrow{%s}=%s$' % (v1a, v2a, fmt_a2(val_a)))
    nb_da_1_s = fix_signs(r'$\overrightarrow{%s}\cdot\overrightarrow{%s}=%s$' % (v1a, v2a, fmt_a2(wrong_a)))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    lg_nb_body = fix_signs(r'Do $\overrightarrow{%s}$, $\overrightarrow{%s}$ %s nên $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%s^\circ$.\\ Suy ra $\overrightarrow{%s}\cdot\overrightarrow{%s}=%s\cdot %s\cdot\cos\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%s\cdot %s\cdot\cos %s^\circ=%s$.' % (v1a, v2a, dir_a, v1a, v2a, ang_a, v1a, v2a, v1a, v2a, v1a, v2a, side_str, side_str, ang_a, fmt_a2(val_a)))
    P2, Q2, R2, S2 = random.choice(symmetries)
    acute = random.choice([True, False])
    v1b = P2 + Q2
    if acute:
        v2b = 'O' + R2
        v3b = P2 + 'O'
        ang_b = '45'
        val_b = Rational(k**2, 2)
        wrong_b = random.choice([Rational(k**2), Rational(-k**2, 2), Rational(2 * k**2)])
        lg_th_step = r'Hai vectơ $\overrightarrow{%s}$, $\overrightarrow{%s}$ cùng hướng, do đó $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\widehat{%s%sO}=45^\circ$.' % (v3b, v2b, v1b, v2b, v1b, v3b, Q2, P2)
    else:
        v2b = R2 + 'O'
        v3b = 'O' + P2
        v4b = P2 + 'O'
        ang_b = '135'
        val_b = Rational(-k**2, 2)
        wrong_b = random.choice([Rational(k**2, 2), Rational(-k**2), Rational(k**2)])
        lg_th_step = r'Hai vectơ $\overrightarrow{%s}$, $\overrightarrow{%s}$ cùng hướng, do đó $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\widehat{%s%sO}=135^\circ$.' % (v2b, v3b, v1b, v2b, v1b, v3b, v1b, v4b, Q2, P2)
    th_da_1_d = fix_signs(r'\True $\overrightarrow{%s}\cdot\overrightarrow{%s}=%s$' % (v1b, v2b, fmt_a2(val_b)))
    th_da_1_s = fix_signs(r'$\overrightarrow{%s}\cdot\overrightarrow{%s}=%s$' % (v1b, v2b, fmt_a2(wrong_b)))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    lg_th_body = fix_signs(lg_th_step + r'\\ Ta có $\overrightarrow{%s}\cdot\overrightarrow{%s}=%s\cdot %s\cdot\cos\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%s\cdot %s\cdot\cos %s^\circ=%s$.' % (v1b, v2b, v1b, v2b, v1b, v2b, side_str, half_diag_str, ang_b, fmt_a2(val_b)))
    P3, Q3, R3, S3 = random.choice(symmetries)
    opp_dir = random.choice([True, False])
    v2c = 'O' + R3
    if opp_dir:
        v1c = R3 + P3
        dir_c = 'ngược hướng'
        ang_c = '180'
        val_c = Rational(-k**2)
        wrong_c = random.choice([Rational(k**2), Rational(-k**2, 2), Rational(-2 * k**2)])
    else:
        v1c = P3 + R3
        dir_c = 'cùng hướng'
        ang_c = '0'
        val_c = Rational(k**2)
        wrong_c = random.choice([Rational(-k**2), Rational(k**2, 2), Rational(2 * k**2)])
    vd_da_1_d = fix_signs(r'\True $\overrightarrow{%s}\cdot\overrightarrow{%s}=%s$' % (v1c, v2c, fmt_a2(val_c)))
    vd_da_1_s = fix_signs(r'$\overrightarrow{%s}\cdot\overrightarrow{%s}=%s$' % (v1c, v2c, fmt_a2(wrong_c)))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    lg_vd_body = fix_signs(r'Hai vectơ $\overrightarrow{%s}$, $\overrightarrow{%s}$ %s, do đó $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%s^\circ$.\\ Suy ra $\overrightarrow{%s}\cdot\overrightarrow{%s}=%s\cdot %s\cdot\cos\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%s\cdot %s\cdot\cos %s^\circ=%s$.' % (v1c, v2c, dir_c, v1c, v2c, ang_c, v1c, v2c, v1c, v2c, v1c, v2c, diag_str, half_diag_str, ang_c, fmt_a2(val_c)))
    P4, Q4, R4, S4 = random.choice(symmetries)
    sign_d = random.choice([1, -1])
    u1d = P4 + Q4
    u2d = P4 + S4
    pr4 = P4 + R4
    rp4 = R4 + P4
    rq4 = R4 + Q4
    ang_name_d = P4 + R4 + Q4
    if sign_d == 1:
        w1d = Q4 + R4
        w2d = Q4 + S4
        neg_prefix = ''
        val_d = Rational(k**2)
        wrong_d = random.choice([Rational(-k**2), Rational(2 * k**2), Rational(k**2, 2)])
    else:
        w1d = R4 + Q4
        w2d = S4 + Q4
        neg_prefix = '-'
        val_d = Rational(-k**2)
        wrong_d = random.choice([Rational(k**2), Rational(-2 * k**2), Rational(-k**2, 2)])
    vdc_da_1_d = fix_signs(r'\True $\left(\overrightarrow{%s}+\overrightarrow{%s}\right)\cdot\left(\overrightarrow{%s}+\overrightarrow{%s}\right)=%s$' % (u1d, u2d, w1d, w2d, fmt_a2(val_d)))
    vdc_da_1_s = fix_signs(r'$\left(\overrightarrow{%s}+\overrightarrow{%s}\right)\cdot\left(\overrightarrow{%s}+\overrightarrow{%s}\right)=%s$' % (u1d, u2d, w1d, w2d, fmt_a2(wrong_d)))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    lg_vdc_body = fix_signs(r'Ta có $\left(\overrightarrow{%s}+\overrightarrow{%s}\right)\cdot\left(\overrightarrow{%s}+\overrightarrow{%s}\right)=\overrightarrow{%s}\cdot\left(\overrightarrow{%s}+\overrightarrow{%s}\right)=\overrightarrow{%s}\cdot\overrightarrow{%s}+\overrightarrow{%s}\cdot\overrightarrow{%s}=%s\overrightarrow{%s}\cdot\overrightarrow{%s}$ (trong đó $%s\perp %s\Rightarrow \overrightarrow{%s}\cdot\overrightarrow{%s}=0$).\\ Ta có $\overrightarrow{%s}\cdot\overrightarrow{%s}=\left|\overrightarrow{%s}\right|\cdot\left|\overrightarrow{%s}\right|\cdot\cos\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%s\cdot %s\cdot\cos\widehat{%s}=%s\cdot %s\cdot\cos 45^\circ=%s$.\\ Vậy $\left(\overrightarrow{%s}+\overrightarrow{%s}\right)\cdot\left(\overrightarrow{%s}+\overrightarrow{%s}\right)=%s$.' % (u1d, u2d, w1d, w2d, pr4, w1d, w2d, pr4, w1d, pr4, w2d, neg_prefix, rp4, rq4, pr4, w2d, pr4, w2d, rp4, rq4, rp4, rq4, rp4, rq4, rp4, rq4, ang_name_d, diag_str, side_str, fmt_a2(Rational(k**2)), u1d, u2d, w1d, w2d, fmt_a2(val_d)))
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

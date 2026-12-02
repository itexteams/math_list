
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


def bt_dang6_p2_b5_c2_hh10(self):
    def fix_signs(s):
        while '+ -' in s or '- -' in s or '+-' in s or '--' in s or '+ +' in s:
            s = s.replace('+ -', '-').replace('- -', '+').replace('+-', '-').replace('--', '+').replace('+ +', '+')
        return s
    def fmt_ka2(val):
        if val == 1:
            return 'a^2'
        if val == -1:
            return '-a^2'
        return '%sa^2' % latex(val)
    cases = [
        (Rational(1, 2), 'trung điểm của $AB$', [(4, 3), (6, 3), (2, 3), (4, 6), (8, 6), (10, 6), (8, 9), (10, 9), (12, 9)]),
        (Rational(1, 3), 'điểm thuộc đoạn $AB$ sao cho $AM=2BM$', [(3, 4), (3, 5), (6, 5), (6, 7), (6, 8)]),
        (Rational(2, 3), 'điểm thuộc đoạn $AB$ sao cho $BM=2AM$', [(3, 2), (3, 4), (3, 5), (6, 4), (6, 5), (6, 7), (6, 8), (9, 6)])
    ]
    t, mo_ta_M, cap_mn = random.choice(cases)
    m, n = random.choice(cap_mn)
    s = 1 + t
    p = (1 + t) / 3
    c1 = p * t
    K = c1 * (m ** 2) - Rational(1, 3) * (n ** 2)
    scale_val = min(4.4 / m, 3.3 / n)
    w = round(m * scale_val, 2)
    h = round(n * scale_val, 2)
    xm = round(float(1 - t) * w, 2)
    xg = round((w + xm) / 3.0, 2)
    yg = round(2.0 * h / 3.0, 2)
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[line width=1pt,line cap=round,line join=round]\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (C) at (%s,0);\n'
        '\\coordinate (B) at (%s,%s);\n'
        '\\coordinate (A) at (0,%s);\n'
        '\\coordinate (M) at (%s,%s);\n'
        '\\coordinate (G) at (%s,%s);\n'
        '\\draw (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw (A)--(C) (B)--(D) (M)--(C) (B)--(G);\n'
        '\\fill (A) circle (1.5pt) node[above left]{$A$};\n'
        '\\fill (B) circle (1.5pt) node[above right]{$B$};\n'
        '\\fill (C) circle (1.5pt) node[below right]{$C$};\n'
        '\\fill (D) circle (1.5pt) node[below left]{$D$};\n'
        '\\fill (M) circle (1.5pt) node[above]{$M$};\n'
        '\\fill (G) circle (1.5pt) node[left]{$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (w, w, h, h, xm, h, xg, yg)
    de_bai_text = fix_signs('Cho hình chữ nhật $ABCD$, $AB=%sa$, $AD=%sa$. Gọi $M$ là %s, $G$ là trọng tâm tam giác $ACM$. Xét tính đúng sai của các khẳng định sau:' % (latex(m), latex(n), mo_ta_M))
    noidungcauhoi = de_bai_text + '\n' + hinh_ve + '\n'
    nb_da_1_d = fix_signs('\\True $\\overrightarrow{CM}=%s\\overrightarrow{BA}-\\overrightarrow{BC}$' % latex(t))
    k_nb = random.choice([2, 3])
    nb_da_1_s = fix_signs(random.choice([
        '$\\overrightarrow{CM}=%s\\overrightarrow{BA}-%s\\overrightarrow{BC}$' % (latex(t), latex(k_nb)),
        '$\\overrightarrow{CM}=%s\\overrightarrow{BA}+\\overrightarrow{BC}$' % latex(t),
        '$\\overrightarrow{CM}=%s\\overrightarrow{BA}-\\overrightarrow{BC}$' % latex(t + 1)
    ]))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_base = fix_signs('Ta có $\\overrightarrow{CM}=\\overrightarrow{BM}-\\overrightarrow{BC}=%s\\overrightarrow{BA}-\\overrightarrow{BC}$.' % latex(t))
    th_da_1_d = fix_signs('\\True $\\overrightarrow{BG}=%s\\overrightarrow{BA}+\\frac{1}{3}\\overrightarrow{BC}$' % latex(p))
    th_da_1_s = fix_signs(random.choice([
        '$\\overrightarrow{BG}=%s\\overrightarrow{BA}+\\frac{1}{3}\\overrightarrow{BC}$' % latex(s),
        '$\\overrightarrow{BG}=%s\\overrightarrow{BA}-\\frac{1}{3}\\overrightarrow{BC}$' % latex(p),
        '$\\overrightarrow{BG}=%s\\overrightarrow{BA}+\\overrightarrow{BC}$' % latex(p)
    ]))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_base = fix_signs('Vì $G$ là trọng tâm của tam giác $ACM$ nên $3\\overrightarrow{BG}=\\overrightarrow{BA}+\\overrightarrow{BM}+\\overrightarrow{BC}=\\overrightarrow{BA}+%s\\overrightarrow{BA}+\\overrightarrow{BC}=%s\\overrightarrow{BA}+\\overrightarrow{BC} \\Rightarrow \\overrightarrow{BG}=%s\\overrightarrow{BA}+\\frac{1}{3}\\overrightarrow{BC}$.' % (latex(t), latex(s), latex(p)))
    vd_da_1_d = fix_signs('\\True $\\overrightarrow{BC}\\cdot\\overrightarrow{BA}=0$')
    vd_da_1_s = fix_signs(random.choice([
        '$\\overrightarrow{BC}\\cdot\\overrightarrow{BA}=%s$' % fmt_ka2(m * n),
        '$\\overrightarrow{BC}\\cdot\\overrightarrow{BA}=%s$' % fmt_ka2(-m * n),
        '$\\overrightarrow{BC}\\cdot\\overrightarrow{BA}=%s$' % fmt_ka2(m + n)
    ]))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_base = fix_signs('Vì $ABCD$ là hình chữ nhật nên $BC=AD=%sa$ và $BC \\perp BA$, suy ra $\\overrightarrow{BC}\\cdot\\overrightarrow{BA}=0$.' % latex(n))
    vdc_da_1_d = fix_signs('\\True $\\overrightarrow{BG}\\cdot\\overrightarrow{CM}=%s$' % fmt_ka2(K))
    wrong_k_candidates = [-K]
    for delta in [-3, -2, -1, 1, 2, 3]:
        if K + delta != 0 and K + delta != K:
            wrong_k_candidates.append(K + delta)
    K_wrong = random.choice(wrong_k_candidates)
    vdc_da_1_s = fix_signs('$\\overrightarrow{BG}\\cdot\\overrightarrow{CM}=%s$' % fmt_ka2(K_wrong))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_base = fix_signs('Ta có $\\overrightarrow{BG}\\cdot\\overrightarrow{CM}=\\left(%s\\overrightarrow{BA}+\\frac{1}{3}\\overrightarrow{BC}\\right)\\left(%s\\overrightarrow{BA}-\\overrightarrow{BC}\\right)=%s\\overrightarrow{BA}^2-\\frac{1}{3}\\overrightarrow{BA}\\cdot\\overrightarrow{BC}-\\frac{1}{3}\\overrightarrow{BC}^2=%s(%sa)^2-\\frac{1}{3}\\cdot 0-\\frac{1}{3}(%sa)^2=%s$.' % (latex(p), latex(t), latex(c1), latex(c1), latex(m), latex(n), fmt_ka2(K)))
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
    loigiai_nb_1 = ('Đúng. ' if '\\True' in nb_da_1 else 'Sai. ') + loigiai_nb_base
    loigiai_th_1 = ('Đúng. ' if '\\True' in th_da_1 else 'Sai. ') + loigiai_th_base
    loigiai_vd_1 = ('Đúng. ' if '\\True' in vd_da_1 else 'Sai. ') + loigiai_vd_base
    loigiai_vdc_1 = ('Đúng. ' if '\\True' in vdc_da_1 else 'Sai. ') + loigiai_vdc_base
    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]
    list_nb_2 = [loigiai_nb_1]
    list_th_2 = [loigiai_th_1]
    list_vd_2 = [loigiai_vd_1]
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

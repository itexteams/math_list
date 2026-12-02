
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


def bt_dang13_p2_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('+-', '-').replace('- -', '+ ')
    def fmt_side(k):
        return 'a' if k == 1 else '%da' % k
    def fmt_coef_seg(k, seg):
        return seg if k == 1 else '%d%s' % (k, seg)
    def fmt_a2(val):
        val = Rational(val)
        if val == 0:
            return '0'
        sign = '-' if val < 0 else ''
        v = abs(val)
        if v.q == 1:
            return sign + ('a^2' if v.p == 1 else '%da^2' % v.p)
        return sign + (r'\dfrac{a^2}{%d}' % v.q if v.p == 1 else r'\dfrac{%da^2}{%d}' % (v.p, v.q))
    cases = [
        (2, 3, 60),
        (1, 2, 60),
        (1, 4, 60),
        (2, 4, 60),
        (2, 5, 60),
        (3, 4, 60),
        (2, 3, 120),
        (3, 4, 120),
        (4, 5, 120)
    ]
    b, c, ang = random.choice(cases)
    d = (b * c) // 2 if ang == 60 else -(b * c) // 2
    t0 = Rational(b**2 + d, c**2 + d)
    is_perp = random.choice([True, False])
    if is_perp:
        t = t0
    else:
        t_pool = [r for r in [Rational(1, 2), Rational(1, 3), Rational(2, 3), Rational(1, 4), Rational(3, 4), Rational(2, 5), Rational(3, 5), Rational(5, 12), Rational(7, 12)] if r != t0]
        t = random.choice(t_pool)
    p, q = t.p, t.q
    ab_str = fmt_side(b)
    ac_str = fmt_side(c)
    lhs_j = fmt_coef_seg(q, 'AJ')
    rhs_j = fmt_coef_seg(p, 'AC')
    t_tex = r'\dfrac{%d}{%d}' % (p, q)
    noidungcauhoi = r'Cho tam giác $ABC$ có $AB=%s$, $AC=%s$, $\widehat{BAC}=%d^\circ$. Gọi $I$ là trung điểm đoạn thẳng $BC$. Điểm $J$ thuộc đoạn $AC$ thỏa mãn $%s=%s$. Xét tính đúng sai của các khẳng định sau:' % (ab_str, ac_str, ang, lhs_j, rhs_j)
    wrong_a = random.choice([v for v in [d + 1, d - 1, -d, 2 * d] if v != d and v != 0])
    nb_da_1_d = fix_signs(r'\True $\overrightarrow{AB}\cdot\overrightarrow{AC}=%s$' % fmt_a2(d))
    nb_da_1_s = fix_signs(r'$\overrightarrow{AB}\cdot\overrightarrow{AC}=%s$' % fmt_a2(wrong_a))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    lg_nb_body = fix_signs(r'$\overrightarrow{AB}\cdot\overrightarrow{AC}=AB\cdot AC\cdot\cos\widehat{BAC}=%s\cdot %s\cdot\cos %d^\circ=%s$.' % (ab_str, ac_str, ang, fmt_a2(d)))
    th_da_1_d = r'\True $\overrightarrow{AI}=\dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{AC}$'
    wrong_b_list = [
        r'$\overrightarrow{AI}=\dfrac{3}{2}\overrightarrow{AB}+\dfrac{3}{2}\overrightarrow{AC}$',
        r'$\overrightarrow{AI}=\overrightarrow{AB}+\overrightarrow{AC}$',
        r'$\overrightarrow{AI}=\dfrac{1}{2}\overrightarrow{AB}-\dfrac{1}{2}\overrightarrow{AC}$',
        r'$\overrightarrow{AI}=2\overrightarrow{AB}+2\overrightarrow{AC}$',
        r'$\overrightarrow{AI}=\dfrac{1}{3}\overrightarrow{AB}+\dfrac{1}{3}\overrightarrow{AC}$'
    ]
    th_da_1_s = random.choice(wrong_b_list)
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    lg_th_body = r'Do $I$ là trung điểm $BC$ nên $\overrightarrow{AI}=\dfrac{1}{2}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)=\dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{AC}$.'
    vd_da_1_d = fix_signs(r'\True $\overrightarrow{BJ}=-\overrightarrow{AB}+%s\overrightarrow{AC}$' % t_tex)
    wrong_c_list = [
        r'$\overrightarrow{BJ}=\overrightarrow{AB}+%s\overrightarrow{AC}$' % t_tex,
        r'$\overrightarrow{BJ}=-\overrightarrow{AB}-%s\overrightarrow{AC}$' % t_tex,
        r'$\overrightarrow{BJ}=\overrightarrow{AB}-%s\overrightarrow{AC}$' % t_tex
    ]
    if q - p != p:
        t_comp = Rational(q - p, q)
        wrong_c_list.append(r'$\overrightarrow{BJ}=-\overrightarrow{AB}+\dfrac{%d}{%d}\overrightarrow{AC}$' % (t_comp.p, t_comp.q))
    vd_da_1_s = fix_signs(random.choice(wrong_c_list))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    lg_vd_body = fix_signs(r'Vì $J$ thuộc đoạn $AC$ thỏa mãn $%s=%s$ nên $\overrightarrow{AJ}=%s\overrightarrow{AC}$.\\ Ta có $\overrightarrow{BJ}=\overrightarrow{BA}+\overrightarrow{AJ}=-\overrightarrow{AB}+%s\overrightarrow{AC}$.' % (lhs_j, rhs_j, t_tex, t_tex))
    val_d = Rational(1, 2) * (-b**2 + t * d - d + t * c**2)
    ab2_tex = fmt_a2(b**2)
    ac2_tex = fmt_a2(c**2)
    d_tex = fmt_a2(d)
    if d > 0:
        inner_num = r'-%s+%s\cdot %s-%s+%s\cdot %s' % (ab2_tex, t_tex, d_tex, d_tex, t_tex, ac2_tex)
    else:
        inner_num = r'-%s+%s\cdot\left(%s\right)-\left(%s\right)+%s\cdot %s' % (ab2_tex, t_tex, d_tex, d_tex, t_tex, ac2_tex)
    if is_perp:
        vdc_da_1_d = r'\True $AI\perp BJ$'
        ang_wrong = random.choice([30, 45, 60])
        vdc_da_1_s = random.choice([
            r'Góc giữa hai đường thẳng $AI$ và $BJ$ bằng $%d^\circ$' % ang_wrong,
            fix_signs(r'$\overrightarrow{AI}\cdot\overrightarrow{BJ}=%s$' % fmt_a2(random.choice([Rational(1), Rational(-1), Rational(2), Rational(1, 2)])))
        ])
    else:
        vdc_da_1_d = fix_signs(r'\True $\overrightarrow{AI}\cdot\overrightarrow{BJ}=%s$' % fmt_a2(val_d))
        vdc_da_1_s = r'$AI\perp BJ$'
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    lg_vdc_core = fix_signs(r'Ta có $\overrightarrow{AI}\cdot\overrightarrow{BJ}=\dfrac{1}{2}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)\left(-\overrightarrow{AB}+%s\overrightarrow{AC}\right)=\dfrac{1}{2}\left(-\overrightarrow{AB}^2+%s\overrightarrow{AB}\cdot\overrightarrow{AC}-\overrightarrow{AB}\cdot\overrightarrow{AC}+%s\overrightarrow{AC}^2\right)=\dfrac{1}{2}\left(%s\right)=%s$.' % (t_tex, t_tex, t_tex, inner_num, fmt_a2(val_d)))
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
    if is_perp:
        if 'Góc' in vdc_da_1:
            lg_vdc_body = lg_vdc_core + r'\\ Vậy $AI\perp BJ$, suy ra góc giữa hai đường thẳng $AI$ và $BJ$ bằng $90^\circ$.'
        else:
            lg_vdc_body = lg_vdc_core + r'\\ Vậy $AI\perp BJ$.'
    else:
        if r'\perp' in vdc_da_1:
            lg_vdc_body = lg_vdc_core + r'\\ Vì $\overrightarrow{AI}\cdot\overrightarrow{BJ}\neq 0$ nên $AI$ không vuông góc với $BJ$.'
        else:
            lg_vdc_body = lg_vdc_core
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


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


def bt_dang14_p2_b5_c2_hh10(self):
    def fix_signs(s):
        while '+ -' in s or '- -' in s or '+-' in s or '--' in s or '+ +' in s:
            s = s.replace('+ -', '-').replace('- -', '+').replace('+-', '-').replace('--', '+').replace('+ +', '+')
        return s
    def fmt_sq(val):
        if val.is_Integer:
            return '%s^2' % latex(val)
        return '\\left(%s\\right)^2' % latex(val)
    cases = [
        (4 * sqrt(2), Rational(6), 45),
        (2 * sqrt(2), Rational(4), 45),
        (3 * sqrt(2), Rational(5), 45),
        (2 * sqrt(2), Rational(6), 45),
        (Rational(4), Rational(6), 60),
        (Rational(4), Rational(5), 60),
        (Rational(2), Rational(4), 60),
        (Rational(6), Rational(8), 60),
        (2 * sqrt(3), Rational(4), 30),
        (2 * sqrt(3), Rational(6), 30)
    ]
    c_len, b_len, goc_A = random.choice(cases)
    cos_val = cos(goc_A * pi / 180)
    P = simplify(c_len * b_len * cos_val)
    c_sq = simplify(c_len ** 2)
    b_sq = simplify(b_len ** 2)
    BC_sq = simplify(b_sq - 2 * P + c_sq)
    BC_len = simplify(sqrt(BC_sq))
    A_k = Rational(b_sq + P, 2)
    B_k = Rational(c_sq + P, 2)
    k_true = Rational(B_k, A_k)
    t_draw = round(min(max(float(k_true), 0.3), 0.8), 2)
    xe = round(1.35 + t_draw * (3.6 - 1.35), 2)
    ye = round(3.35 + t_draw * (0.0 - 3.35), 2)
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[line width=1pt,line cap=round,line join=round]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (3.6,0);\n'
        '\\coordinate (A) at (1.35,3.35);\n'
        '\\coordinate (D) at (1.8,0);\n'
        '\\coordinate (E) at (%s,%s);\n'
        '\\draw (A)--(B)--(C)--cycle;\n'
        '\\draw (A)--(D) (B)--(E);\n'
        '\\fill (A) circle (1.5pt) node[above]{$A$};\n'
        '\\fill (B) circle (1.5pt) node[below left]{$B$};\n'
        '\\fill (C) circle (1.5pt) node[below right]{$C$};\n'
        '\\fill (D) circle (1.5pt) node[below]{$D$};\n'
        '\\fill (E) circle (1.5pt) node[right]{$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (xe, ye)
    de_bai_text = fix_signs('Cho tam giác $ABC$ có $AB=%s$, $AC=%s$, $\\widehat{BAC}=%s^\\circ$. Gọi $D$ là trung điểm của đoạn thẳng $BC$. Điểm $E$ thoả mãn $\\overrightarrow{AE}=k\\overrightarrow{AC}$ ($k \\in \\mathbb{R}$). Xét tính đúng sai của các khẳng định sau:' % (latex(c_len), latex(b_len), goc_A))
    noidungcauhoi = de_bai_text + '\n' + hinh_ve + '\n'
    nb_da_1_d = fix_signs('\\True $\\overrightarrow{AB}\\cdot\\overrightarrow{AC}=%s$' % latex(P))
    p_wrong_list = [P - 4, P + 4, P - 2, P + 6, -P]
    P_wrong = random.choice([val for val in p_wrong_list if val != P])
    nb_da_1_s = fix_signs('$\\overrightarrow{AB}\\cdot\\overrightarrow{AC}=%s$' % latex(P_wrong))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_base = fix_signs('Ta có $\\overrightarrow{AB}\\cdot\\overrightarrow{AC}=AB\\cdot AC\\cdot\\cos A=%s\\cdot %s\\cdot\\cos %s^\\circ=%s$.' % (latex(c_len), latex(b_len), goc_A, latex(P)))
    th_da_1_d = '\\True $\\overrightarrow{AD}=\\frac{1}{2}\\overrightarrow{AB}+\\frac{1}{2}\\overrightarrow{AC}$'
    th_da_1_s = random.choice([
        '$\\overrightarrow{AD}=\\frac{1}{2}\\overrightarrow{AB}-\\frac{1}{2}\\overrightarrow{AC}$',
        '$\\overrightarrow{AD}=\\overrightarrow{AB}+\\overrightarrow{AC}$',
        '$\\overrightarrow{AD}=\\frac{1}{3}\\overrightarrow{AB}+\\frac{1}{3}\\overrightarrow{AC}$'
    ])
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_base = 'Vì $D$ là trung điểm của $BC$ nên $\\overrightarrow{AD}=\\frac{1}{2}\\overrightarrow{AB}+\\frac{1}{2}\\overrightarrow{AC}$.'
    vd_da_1_d = fix_signs('\\True $BC=%s$' % latex(BC_len))
    bc_wrong_list = [simplify(sqrt(BC_sq + 25)), simplify(sqrt(BC_sq + 4)), simplify(sqrt(BC_sq + 9)), simplify(BC_len + 1)]
    BC_wrong = random.choice([val for val in bc_wrong_list if val != BC_len])
    vd_da_1_s = fix_signs('$BC=%s$' % latex(BC_wrong))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_base = fix_signs('Ta có $\\overrightarrow{BC}=\\overrightarrow{AC}-\\overrightarrow{AB}$. Khi đó $\\overrightarrow{BC}^2=\\left(\\overrightarrow{AC}-\\overrightarrow{AB}\\right)^2=\\overrightarrow{AC}^2-2\\overrightarrow{AC}\\cdot\\overrightarrow{AB}+\\overrightarrow{AB}^2=%s-2\\cdot %s+%s=%s \\Rightarrow BC=%s$.' % (fmt_sq(b_len), latex(P), fmt_sq(c_len), latex(BC_sq), latex(BC_len)))
    vdc_da_1_d = fix_signs('\\True $AD \\perp BE$ khi $k=%s$' % latex(k_true))
    k_wrong_list = [1 - k_true, Rational(B_k + 1, A_k), Rational(B_k, A_k + 2), Rational(A_k, B_k)]
    k_wrong = random.choice([val for val in k_wrong_list if val != k_true and val > 0])
    vdc_da_1_s = fix_signs('$AD \\perp BE$ khi $k=%s$' % latex(k_wrong))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_base = fix_signs('Ta có $\\overrightarrow{BE}=\\overrightarrow{AE}-\\overrightarrow{AB}=k\\overrightarrow{AC}-\\overrightarrow{AB}$. \\\\ Từ đó $\\overrightarrow{AD}\\cdot\\overrightarrow{BE}=\\frac{1}{2}\\left(\\overrightarrow{AB}+\\overrightarrow{AC}\\right)\\cdot\\left(k\\overrightarrow{AC}-\\overrightarrow{AB}\\right)=\\frac{1}{2}\\left(k\\overrightarrow{AB}\\cdot\\overrightarrow{AC}+k\\overrightarrow{AC}^2-\\overrightarrow{AB}^2-\\overrightarrow{AB}\\cdot\\overrightarrow{AC}\\right)=\\frac{1}{2}\\left[%sk+%s\\cdot k-%s-%s\\right]=%sk-%s$. \\\\ Khi đó $AD \\perp BE \\Leftrightarrow \\overrightarrow{AD}\\cdot\\overrightarrow{BE}=0 \\Leftrightarrow %sk-%s=0 \\Leftrightarrow k=%s$.' % (latex(P), fmt_sq(b_len), fmt_sq(c_len), latex(P), latex(A_k), latex(B_k), latex(A_k), latex(B_k), latex(k_true)))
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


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


def bt_dang8_p2_b5_c2_hh10(self):
    def fix_signs(s):
        while '+ -' in s or '- -' in s or '+-' in s or '--' in s or '+ +' in s:
            s = s.replace('+ -', '-').replace('- -', '+').replace('+-', '-').replace('--', '+').replace('+ +', '+')
        return s
    def fmt_ka2(val):
        if val == 0:
            return '0'
        if val == 1:
            return 'a^2'
        if val == -1:
            return '-a^2'
        if val.q == 1:
            return '%sa^2' % val.p
        if val.p == 1:
            return '\\frac{a^2}{%s}' % val.q
        if val.p == -1:
            return '-\\frac{a^2}{%s}' % val.q
        return '\\frac{%s}{%s}a^2' % (val.p, val.q)
    k = random.choice([1, 2, 3, 4])
    canh_str = 'a' if k == 1 else '%sa' % k
    canh_sq_str = 'a^2' if k == 1 else '(%sa)^2' % k
    canh_half_str = '\\frac{a}{2}' if k == 1 else ('a' if k == 2 else '\\frac{%sa}{2}' % k)
    diag_str = 'a\\sqrt{2}' if k == 1 else '%sa\\sqrt{2}' % k
    k2 = k ** 2
    P_abca = Rational(-k2)
    P_amac = Rational(k2, 2)
    P_vd = Rational(k2, 2)
    P_vdc = Rational(k2)
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[line width=1pt,line cap=round,line join=round]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (3.6,0);\n'
        '\\coordinate (C) at (3.6,3.6);\n'
        '\\coordinate (D) at (0,3.6);\n'
        '\\coordinate (O) at (1.8,1.8);\n'
        '\\coordinate (M) at (1.8,0);\n'
        '\\coordinate (P) at (0,1.8);\n'
        '\\coordinate (G) at (0.6,1.2);\n'
        '\\draw (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw (A)--(C) (B)--(D) (D)--(M) (M)--(P);\n'
        '\\fill (A) circle (1.5pt) node[below left]{$A$};\n'
        '\\fill (B) circle (1.5pt) node[below right]{$B$};\n'
        '\\fill (C) circle (1.5pt) node[above right]{$C$};\n'
        '\\fill (D) circle (1.5pt) node[above left]{$D$};\n'
        '\\fill (O) circle (1.5pt) node[right]{$O$};\n'
        '\\fill (M) circle (1.5pt) node[below]{$M$};\n'
        '\\fill (G) circle (1.5pt) node[below left]{$G$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    de_bai_text = fix_signs('Cho hình vuông $ABCD$ tâm $O$, có cạnh $%s$. Biết $M$ là trung điểm của $AB$, $G$ là trọng tâm tam giác $ADM$. Xét tính đúng sai của các khẳng định sau:' % canh_str)
    noidungcauhoi = de_bai_text + '\n' + hinh_ve + '\n'
    nb_da_1_d = fix_signs('\\True $\\overrightarrow{AB}\\cdot\\overrightarrow{CA}=%s$' % fmt_ka2(P_abca))
    nb_wrong_list = [Rational(k2), Rational(2 * k2), Rational(-2 * k2)]
    nb_da_1_s = fix_signs('$\\overrightarrow{AB}\\cdot\\overrightarrow{CA}=%s$' % fmt_ka2(random.choice(nb_wrong_list)))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_base = fix_signs('Độ dài đường chéo hình vuông $ABCD$ cạnh $%s$ là $AC=BD=\\sqrt{%s+%s}=%s$. Ta có $\\overrightarrow{AB}\\cdot\\overrightarrow{CA}=-\\overrightarrow{AB}\\cdot\\overrightarrow{AC}=-\\left|\\overrightarrow{AB}\\right|\\cdot\\left|\\overrightarrow{AC}\\right|\\cdot\\cos\\left(\\overrightarrow{AB},\\overrightarrow{AC}\\right)=-AB\\cdot AC\\cdot\\cos\\widehat{BAC}=-%s\\cdot %s\\cdot\\cos 45^\\circ=%s$.' % (canh_str, canh_sq_str, canh_sq_str, diag_str, canh_str, diag_str, fmt_ka2(P_abca)))
    th_da_1_d = fix_signs('\\True $\\overrightarrow{AM}\\cdot\\overrightarrow{AC}=%s$' % fmt_ka2(P_amac))
    th_wrong_list = [Rational(k2, 3), Rational(k2, 4), Rational(k2), Rational(-k2, 2)]
    th_da_1_s = fix_signs('$\\overrightarrow{AM}\\cdot\\overrightarrow{AC}=%s$' % fmt_ka2(random.choice(th_wrong_list)))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_base = fix_signs('Ta có $\\overrightarrow{AM}\\cdot\\overrightarrow{AC}=\\left|\\overrightarrow{AM}\\right|\\cdot\\left|\\overrightarrow{AC}\\right|\\cdot\\cos\\left(\\overrightarrow{AM},\\overrightarrow{AC}\\right)=AM\\cdot AC\\cdot\\cos\\widehat{CAM}=%s\\cdot %s\\cdot\\cos 45^\\circ=%s$.' % (canh_half_str, diag_str, fmt_ka2(P_amac)))
    vd_da_1_d = fix_signs('\\True $\\overrightarrow{AD}\\cdot\\overrightarrow{BD}+\\overrightarrow{OM}\\cdot\\overrightarrow{AC}=%s$' % fmt_ka2(P_vd))
    vd_wrong_list = [Rational(k2), Rational(3 * k2, 2), Rational(-k2, 2), Rational(k2, 3)]
    vd_da_1_s = fix_signs('$\\overrightarrow{AD}\\cdot\\overrightarrow{BD}+\\overrightarrow{OM}\\cdot\\overrightarrow{AC}=%s$' % fmt_ka2(random.choice(vd_wrong_list)))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_base = fix_signs('Ta có $\\overrightarrow{AD}\\cdot\\overrightarrow{BD}+\\overrightarrow{OM}\\cdot\\overrightarrow{AC}=\\overrightarrow{DA}\\cdot\\overrightarrow{DB}+\\frac{1}{2}\\overrightarrow{DA}\\cdot\\overrightarrow{AC}=\\left|\\overrightarrow{DA}\\right|\\cdot\\left|\\overrightarrow{DB}\\right|\\cdot\\cos\\left(\\overrightarrow{DA},\\overrightarrow{DB}\\right)-\\frac{1}{2}\\overrightarrow{AD}\\cdot\\overrightarrow{AC}=DA\\cdot DB\\cdot\\cos\\widehat{ADB}-\\frac{1}{2}AD\\cdot AC\\cdot\\cos\\widehat{CAD}=%s\\cdot %s\\cdot\\cos 45^\\circ-\\frac{1}{2}\\cdot %s\\cdot %s\\cdot\\cos 45^\\circ=%s-%s=%s$.' % (canh_str, diag_str, canh_str, diag_str, fmt_ka2(Rational(k2)), fmt_ka2(Rational(k2, 2)), fmt_ka2(P_vd)))
    vdc_da_1_d = fix_signs('\\True $\\left(\\overrightarrow{AB}+\\overrightarrow{AD}\\right)\\left(\\overrightarrow{BD}+\\overrightarrow{BC}\\right)=%s$' % fmt_ka2(P_vdc))
    vdc_wrong_list = [Rational(-k2), Rational(2 * k2), Rational(k2, 2), Rational(3 * k2)]
    vdc_da_1_s = fix_signs('$\\left(\\overrightarrow{AB}+\\overrightarrow{AD}\\right)\\left(\\overrightarrow{BD}+\\overrightarrow{BC}\\right)=%s$' % fmt_ka2(random.choice(vdc_wrong_list)))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_base = fix_signs('Ta có $\\overrightarrow{AB}+\\overrightarrow{AD}=\\overrightarrow{AC}$ (quy tắc hình bình hành). Do đó $\\left(\\overrightarrow{AB}+\\overrightarrow{AD}\\right)\\left(\\overrightarrow{BD}+\\overrightarrow{BC}\\right)=\\overrightarrow{AC}\\cdot\\left(\\overrightarrow{BD}+\\overrightarrow{BC}\\right)=\\underbrace{\\overrightarrow{AC}\\cdot\\overrightarrow{BD}}_{0}+\\overrightarrow{AC}\\cdot\\overrightarrow{BC}=\\overrightarrow{CA}\\cdot\\overrightarrow{CB}=\\left|\\overrightarrow{CA}\\right|\\cdot\\left|\\overrightarrow{CB}\\right|\\cdot\\cos\\widehat{ACB}=%s\\cdot %s\\cdot\\cos 45^\\circ=%s$ (trong đó $\\overrightarrow{AC}\\cdot\\overrightarrow{BD}=0$ vì $\\overrightarrow{AC}\\perp\\overrightarrow{BD}$).' % (diag_str, canh_str, fmt_ka2(P_vdc)))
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

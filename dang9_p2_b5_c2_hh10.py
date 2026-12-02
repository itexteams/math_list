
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


def bt_dang9_p2_b5_c2_hh10(self):
    def fix_signs(s):
        while '+ -' in s or '- -' in s or '+-' in s or '--' in s or '+ +' in s:
            s = s.replace('+ -', '-').replace('- -', '+').replace('+-', '-').replace('--', '+').replace('+ +', '+')
        return s
    cases = [
        (Rational(1, 2), 'trung điểm của $BC$'),
        (Rational(1, 3), 'điểm thuộc đoạn $BC$ sao cho $BC=3BE$'),
        (Rational(2, 3), 'điểm thuộc đoạn $BC$ sao cho $BE=2EC$'),
        (Rational(1, 4), 'điểm thuộc đoạn $BC$ sao cho $BC=4BE$'),
        (Rational(3, 4), 'điểm thuộc đoạn $BC$ sao cho $BE=3EC$'),
        (Rational(1, 5), 'điểm thuộc đoạn $BC$ sao cho $BC=5BE$'),
        (Rational(3, 5), 'điểm thuộc đoạn $BC$ sao cho $3EC=2BE$')
    ]
    p, mo_ta_E = random.choice(cases)
    q = (1 + p) / 2
    sa = random.choice([1, 2, 3])
    canh_str = 'a' if sa == 1 else '%sa' % latex(sa)
    c_b1 = 1 - q
    c_b2 = q
    c_c1 = -q
    c_c2 = q - p
    d1 = c_b1 * c_c1
    d2 = c_b1 * c_c2 + c_b2 * c_c1
    d3 = c_b2 * c_c2
    af1 = c_b1 ** 2
    af2 = 2 * c_b1 * c_b2
    af3 = c_b2 ** 2
    k_len = af1 + af3
    ef1 = c_c1 ** 2
    ef2 = 2 * c_c1 * c_c2
    ef3 = c_c2 ** 2
    L = 3.6
    ye = round(float(p) * L, 2)
    xf = round((1.0 - float(q)) * L, 2)
    yf = round(float(q) * L, 2)
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[line width=1pt,line cap=round,line join=round]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (%s,0);\n'
        '\\coordinate (C) at (%s,%s);\n'
        '\\coordinate (D) at (0,%s);\n'
        '\\coordinate (E) at (%s,%s);\n'
        '\\coordinate (F) at (%s,%s);\n'
        '\\draw (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw (B)--(D) (A)--(E) (A)--(F) (E)--(F);\n'
        '\\fill (A) circle (1.5pt) node[below left]{$A$};\n'
        '\\fill (B) circle (1.5pt) node[below right]{$B$};\n'
        '\\fill (C) circle (1.5pt) node[above right]{$C$};\n'
        '\\fill (D) circle (1.5pt) node[above left]{$D$};\n'
        '\\fill (E) circle (1.5pt) node[right]{$E$};\n'
        '\\fill (F) circle (1.5pt) node[above right]{$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (L, L, L, L, L, ye, xf, yf)
    de_bai_text = fix_signs('Cho hình vuông $ABCD$ cạnh $%s$. Lấy $E$ là %s, điểm $F$ thoả mãn $\\overrightarrow{BF}=%s\\overrightarrow{BD}$. Xét tính đúng sai của các khẳng định sau:' % (canh_str, mo_ta_E, latex(q)))
    noidungcauhoi = de_bai_text + '\n' + hinh_ve + '\n'
    nb_da_1_d = fix_signs('\\True $\\overrightarrow{AE}=\\overrightarrow{AB}+%s\\overrightarrow{AD}$' % latex(p))
    p_alt = Rational(1, 3) if p == Rational(1, 2) else (1 - p)
    nb_da_1_s = fix_signs(random.choice([
        '$\\overrightarrow{AE}=\\overrightarrow{AB}-%s\\overrightarrow{AD}$' % latex(p),
        '$\\overrightarrow{AE}=\\overrightarrow{AB}+%s\\overrightarrow{AD}$' % latex(p_alt),
        '$\\overrightarrow{AE}=%s\\overrightarrow{AB}+\\overrightarrow{AD}$' % latex(p)
    ]))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_base = fix_signs('Ta có $\\overrightarrow{AE}=\\overrightarrow{AB}+\\overrightarrow{BE}=\\overrightarrow{AB}+%s\\overrightarrow{BC}=\\overrightarrow{AB}+%s\\overrightarrow{AD}$.' % (latex(p), latex(p)))
    th_da_1_d = fix_signs('\\True $\\overrightarrow{AF}=%s\\overrightarrow{AB}+%s\\overrightarrow{AD}$' % (latex(c_b1), latex(c_b2)))
    th_da_1_s = fix_signs(random.choice([
        '$\\overrightarrow{AF}=%s\\overrightarrow{AB}+%s\\overrightarrow{AD}$' % (latex(c_b1), latex(c_b2 + Rational(1, 2))),
        '$\\overrightarrow{AF}=%s\\overrightarrow{AB}+%s\\overrightarrow{AD}$' % (latex(c_b2), latex(c_b1)),
        '$\\overrightarrow{AF}=%s\\overrightarrow{AB}-%s\\overrightarrow{AD}$' % (latex(c_b1), latex(c_b2))
    ]))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_base = fix_signs('Ta có $\\overrightarrow{AF}=\\overrightarrow{AB}+\\overrightarrow{BF}=\\overrightarrow{AB}+%s\\overrightarrow{BD}=\\overrightarrow{AB}+%s\\left(\\overrightarrow{AD}-\\overrightarrow{AB}\\right)=%s\\overrightarrow{AB}+%s\\overrightarrow{AD}$.' % (latex(q), latex(q), latex(c_b1), latex(c_b2)))
    vd_da_1_d = fix_signs('\\True $\\overrightarrow{EF}=%s\\overrightarrow{AB}+%s\\overrightarrow{AD}$' % (latex(c_c1), latex(c_c2)))
    vd_da_1_s = fix_signs(random.choice([
        '$\\overrightarrow{EF}=%s\\overrightarrow{AB}-%s\\overrightarrow{AD}$' % (latex(c_c1), latex(c_c2)),
        '$\\overrightarrow{EF}=%s\\overrightarrow{AB}+%s\\overrightarrow{AD}$' % (latex(q), latex(c_c2)),
        '$\\overrightarrow{EF}=%s\\overrightarrow{AB}+%s\\overrightarrow{AD}$' % (latex(c_c1), latex(q + p))
    ]))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_base = fix_signs('Ta có $\\overrightarrow{EF}=\\overrightarrow{AF}-\\overrightarrow{AE}=\\left(%s\\overrightarrow{AB}+%s\\overrightarrow{AD}\\right)-\\left(\\overrightarrow{AB}+%s\\overrightarrow{AD}\\right)=%s\\overrightarrow{AB}+%s\\overrightarrow{AD}$.' % (latex(c_b1), latex(c_b2), latex(p), latex(c_c1), latex(c_c2)))
    vdc_da_1_d = '\\True Tam giác $AEF$ vuông cân'
    vdc_da_1_s = random.choice([
        'Tam giác $AEF$ đều',
        'Tam giác $AEF$ vuông tại $E$',
        'Tam giác $AEF$ vuông tại $A$'
    ])
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_base = fix_signs('Ta có $\\overrightarrow{AF}\\cdot\\overrightarrow{EF}=\\left(%s\\overrightarrow{AB}+%s\\overrightarrow{AD}\\right)\\cdot\\left(%s\\overrightarrow{AB}+%s\\overrightarrow{AD}\\right)=%s\\overrightarrow{AB}^2%s\\overrightarrow{AB}\\cdot\\overrightarrow{AD}+%s\\overrightarrow{AD}^2=0 \\Rightarrow AF \\perp EF$. \\\\ Ta có $\\overrightarrow{AF}^2=\\left(%s\\overrightarrow{AB}+%s\\overrightarrow{AD}\\right)^2=%s\\overrightarrow{AB}^2+%s\\overrightarrow{AB}\\cdot\\overrightarrow{AD}+%s\\overrightarrow{AD}^2=%s\\overrightarrow{AB}^2$. \\\\ $\\overrightarrow{EF}^2=\\left(%s\\overrightarrow{AB}+%s\\overrightarrow{AD}\\right)^2=%s\\overrightarrow{AB}^2%s\\overrightarrow{AB}\\cdot\\overrightarrow{AD}+%s\\overrightarrow{AD}^2=%s\\overrightarrow{AB}^2$. \\\\ $\\Rightarrow AF^2=EF^2=%s\\overrightarrow{AB}^2 \\Rightarrow AF=EF$. Vậy tam giác $AEF$ vuông cân tại $F$.' % (latex(c_b1), latex(c_b2), latex(c_c1), latex(c_c2), latex(d1), latex(d2), latex(d3), latex(c_b1), latex(c_b2), latex(af1), latex(af2), latex(af3), latex(k_len), latex(c_c1), latex(c_c2), latex(ef1), latex(ef2), latex(ef3), latex(k_len), latex(k_len)))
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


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


def bt_dang12_p2_b5_c2_hh10(self):
    def fix_signs(s):
        while '+ -' in s or '- -' in s or '+-' in s or '--' in s or '+ +' in s:
            s = s.replace('+ -', '-').replace('- -', '+').replace('+-', '-').replace('--', '+').replace('+ +', '+')
        return s
    def fmt_len(coef):
        if coef == 1:
            return 'a'
        if coef.is_Integer:
            return '%sa' % latex(coef)
        num_part, rad_part = coef.as_coeff_Mul()
        if num_part == 1:
            return 'a%s' % latex(rad_part)
        return '%sa%s' % (latex(num_part), latex(rad_part))
    def fmt_sq_len(coef):
        if coef == 1:
            return 'a^2'
        return '(%s)^2' % fmt_len(coef)
    def fmt_ka2(val):
        if val == 0:
            return '0'
        if val == 1:
            return 'a^2'
        if val == -1:
            return '-a^2'
        return '%sa^2' % latex(val)
    cases = [
        (Rational(1), Rational(2), 60),
        (Rational(2), Rational(4), 60),
        (Rational(3), Rational(6), 60),
        (sqrt(3), Rational(2), 30),
        (2 * sqrt(3), Rational(4), 30),
        (Rational(1), sqrt(2), 45),
        (Rational(2), 2 * sqrt(2), 45)
    ]
    c_ab, c_bc, goc_B = random.choice(cases)
    goc_C = 90 - goc_B
    c_ac = simplify(sqrt(c_bc ** 2 - c_ab ** 2))
    cos_B = simplify(c_ab / c_bc)
    cos_C = simplify(c_ac / c_bc)
    P_babc = simplify(c_ab * c_bc * cos_B)
    P_bcca = simplify(-c_bc * c_ac * cos_C)
    S_all = simplify(-P_babc + P_bcca)
    noidungcauhoi = fix_signs('Cho tam giác $ABC$ vuông tại $A$ có $AB=%s$, $BC=%s$. Xét tính đúng sai của các khẳng định sau:\n' % (fmt_len(c_ab), fmt_len(c_bc)))
    nb_da_1_d = '\\True $\\widehat{ACB}=%s^\\circ$' % goc_C
    wrong_angles = [ang for ang in [30, 45, 60, 75] if ang != goc_C]
    nb_da_1_s = '$\\widehat{ACB}=%s^\\circ$' % random.choice(wrong_angles)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_base = fix_signs('Xét tam giác vuông $ABC$: $AC=\\sqrt{BC^2-AB^2}=\\sqrt{%s-%s}=%s$. Khi đó $\\cos\\widehat{ABC}=\\frac{AB}{BC}=\\frac{%s}{%s}=%s \\Rightarrow \\widehat{ABC}=%s^\\circ \\Rightarrow \\widehat{ACB}=%s^\\circ$.' % (fmt_sq_len(c_bc), fmt_sq_len(c_ab), fmt_len(c_ac), fmt_len(c_ab), fmt_len(c_bc), latex(cos_B), goc_B, goc_C))
    th_da_1_d = fix_signs('\\True $\\overrightarrow{BA}\\cdot\\overrightarrow{BC}=%s$' % fmt_ka2(P_babc))
    wrong_p1 = [val for val in [-P_babc, P_babc + 1, P_babc + 2, 2 * P_babc] if val != P_babc and val != 0]
    th_da_1_s = fix_signs('$\\overrightarrow{BA}\\cdot\\overrightarrow{BC}=%s$' % fmt_ka2(random.choice(wrong_p1)))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_base = fix_signs('Ta có $\\overrightarrow{BA}\\cdot\\overrightarrow{BC}=\\left|\\overrightarrow{BA}\\right|\\cdot\\left|\\overrightarrow{BC}\\right|\\cdot\\cos\\left(\\overrightarrow{BA},\\overrightarrow{BC}\\right)=BA\\cdot BC\\cdot\\cos\\widehat{ABC}=%s\\cdot %s\\cdot %s=%s$.' % (fmt_len(c_ab), fmt_len(c_bc), latex(cos_B), fmt_ka2(P_babc)))
    vd_da_1_d = fix_signs('\\True $\\overrightarrow{BC}\\cdot\\overrightarrow{CA}=%s$' % fmt_ka2(P_bcca))
    wrong_p2 = [val for val in [-P_bcca, P_bcca - 1, P_bcca - 2, 2 * P_bcca] if val != P_bcca and val != 0]
    vd_da_1_s = fix_signs('$\\overrightarrow{BC}\\cdot\\overrightarrow{CA}=%s$' % fmt_ka2(random.choice(wrong_p2)))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_base = fix_signs('Ta có $\\overrightarrow{BC}\\cdot\\overrightarrow{CA}=-\\overrightarrow{CB}\\cdot\\overrightarrow{CA}=-\\left|\\overrightarrow{CB}\\right|\\cdot\\left|\\overrightarrow{CA}\\right|\\cos\\widehat{ACB}=-CB\\cdot CA\\cdot\\cos %s^\\circ=-%s\\cdot %s\\cdot %s=%s$.' % (goc_C, fmt_len(c_bc), fmt_len(c_ac), latex(cos_C), fmt_ka2(P_bcca)))
    vdc_da_1_d = fix_signs('\\True $\\overrightarrow{AB}\\cdot\\overrightarrow{BC}+\\overrightarrow{BC}\\cdot\\overrightarrow{CA}+\\overrightarrow{CA}\\cdot\\overrightarrow{AB}=%s$' % fmt_ka2(S_all))
    wrong_s = [val for val in [-S_all, S_all - 1, S_all + 1, S_all - 2, S_all + 2] if val != S_all and val != 0]
    vdc_da_1_s = fix_signs('$\\overrightarrow{AB}\\cdot\\overrightarrow{BC}+\\overrightarrow{BC}\\cdot\\overrightarrow{CA}+\\overrightarrow{CA}\\cdot\\overrightarrow{AB}=%s$' % fmt_ka2(random.choice(wrong_s)))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_base = fix_signs('Vì tam giác $ABC$ vuông tại $A$ nên $\\overrightarrow{CA}\\cdot\\overrightarrow{AB}=0$. Ta có $\\overrightarrow{AB}\\cdot\\overrightarrow{BC}=%s$, $\\overrightarrow{BC}\\cdot\\overrightarrow{CA}=%s$. Suy ra $\\overrightarrow{AB}\\cdot\\overrightarrow{BC}+\\overrightarrow{BC}\\cdot\\overrightarrow{CA}+\\overrightarrow{CA}\\cdot\\overrightarrow{AB}=%s+%s=%s$.' % (fmt_ka2(-P_babc), fmt_ka2(P_bcca), fmt_ka2(-P_babc), fmt_ka2(P_bcca), fmt_ka2(S_all)))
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

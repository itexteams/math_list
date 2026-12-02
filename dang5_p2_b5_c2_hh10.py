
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


def bt_dang5_p2_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('+-', '-').replace('- -', '+ ')
    k = random.choice([2, 4, 6, 8])
    m = k // 2
    ob_str = r'\sqrt{3}' if m == 1 else r'%d\sqrt{3}' % m
    noidungcauhoi = r'Cho hình thoi $ABCD$ tâm $O$ có cạnh bằng $%d$ và góc $B$ bằng $60^\circ$. Xét tính đúng sai của các khẳng định sau:' % (k,)
    tikz_code = (
    r'\begin{center}' + '\n'
    r'\begin{tikzpicture}[line width=1pt]' + '\n'
    r'\coordinate (O) at (0,0);' + '\n'
    r'\coordinate (A) at (-0.92,1.31);' + '\n'
    r'\coordinate (B) at (2.27,1.59);' + '\n'
    r'\coordinate (C) at (0.92,-1.31);' + '\n'
    r'\coordinate (D) at (-2.27,-1.59);' + '\n'
    r'\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;' + '\n'
    r'\draw[line width=1pt] (A)--(C) (B)--(D);' + '\n'
    r'\draw[line width=1pt] (B) ++(185:0.95) arc (185:245:0.95);' + '\n'
    r'\path (B) ++(215:0.62) node[fill=white,inner sep=1pt] {$60^\circ$};' + '\n'
    r'\foreach \p in {A,B,C,D,O} \fill (\p) circle (1.5pt);' + '\n'
    r'\node[above left] at (A) {$A$};' + '\n'
    r'\node[above right] at (B) {$B$};' + '\n'
    r'\node[below right] at (C) {$C$};' + '\n'
    r'\node[below left] at (D) {$D$};' + '\n'
    r'\node[left] at (O) {$O$};' + '\n'
    r'\end{tikzpicture}' + '\n'
    r'\end{center}'
    )
    u1a, u2a, ang_a, tri_a = random.choice([
        ('AB', 'AC', 'BAC', 'ABC'),
        ('CB', 'CA', 'BCA', 'ABC'),
        ('AD', 'AC', 'DAC', 'ADC'),
        ('CD', 'CA', 'DCA', 'ADC')
    ])
    wrong_a = random.choice([30, 45, 90, 120])
    nb_da_1_d = fix_signs(r'\True $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=60^\circ$' % (u1a, u2a))
    nb_da_1_s = fix_signs(r'$\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%d^\circ$' % (u1a, u2a, wrong_a))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    if tri_a == 'ABC':
        lg_nb_body = fix_signs(r'Xét tam giác $ABC$ có $AB=BC=%d$ và $\widehat{ABC}=60^\circ\Rightarrow \triangle ABC$ đều cạnh $%d$.\\ Suy ra $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\widehat{%s}=60^\circ$.' % (k, k, u1a, u2a, ang_a))
    else:
        lg_nb_body = fix_signs(r'Vì $ABCD$ là hình thoi nên $\widehat{ADC}=\widehat{ABC}=60^\circ$ và $AD=DC=%d\Rightarrow \triangle ADC$ đều cạnh $%d$.\\ Suy ra $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\widehat{%s}=60^\circ$.' % (k, k, u1a, u2a, ang_a))
    u1b, u2b, u2b_rev, ang_b = random.choice([
        ('AB', 'DA', 'AD', 'BAD'),
        ('AD', 'BA', 'AB', 'BAD'),
        ('CB', 'DC', 'CD', 'BCD'),
        ('CD', 'BC', 'CB', 'BCD')
    ])
    wrong_b = random.choice([30, 45, 90, 120, 150])
    th_da_1_d = fix_signs(r'\True $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=60^\circ$' % (u1b, u2b))
    th_da_1_s = fix_signs(r'$\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%d^\circ$' % (u1b, u2b, wrong_b))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    lg_th_body = fix_signs(r'Xét hình thoi $ABCD$ có $\widehat{ABC}=60^\circ\Rightarrow \widehat{%s}=120^\circ$.\\ Khi đó $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\widehat{%s}=180^\circ-120^\circ=60^\circ$.' % (ang_b, u1b, u2b, u1b, u2b_rev, ang_b))
    u1c, u2c, ang_c, deg_c, sgn_c = random.choice([
        ('DA', 'DC', 'ADC', 60, 1),
        ('BA', 'BC', 'ABC', 60, 1),
        ('AB', 'AD', 'BAD', 120, -1),
        ('CB', 'CD', 'BCD', 120, -1)
    ])
    val_c = sgn_c * (k**2 // 2)
    wrong_c = random.choice([v for v in [-val_c, val_c + 1, val_c - 1, val_c + 2, sgn_c * k**2] if v != val_c])
    vd_da_1_d = fix_signs(r'\True $\overrightarrow{%s}\cdot\overrightarrow{%s}=%d$' % (u1c, u2c, val_c))
    vd_da_1_s = fix_signs(r'$\overrightarrow{%s}\cdot\overrightarrow{%s}=%d$' % (u1c, u2c, wrong_c))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    lg_vd_body = fix_signs(r'Ta có $\overrightarrow{%s}\cdot\overrightarrow{%s}=\left|\overrightarrow{%s}\right|\cdot\left|\overrightarrow{%s}\right|\cdot\cos\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%s\cdot %s\cdot\cos\widehat{%s}=%d\cdot %d\cdot\cos %d^\circ=%d$.' % (u1c, u2c, u1c, u2c, u1c, u2c, u1c, u2c, ang_c, k, k, deg_c, val_c))
    u1d, u2d, rev_u1d, seg_o, ang_d, sgn_d = random.choice([
        ('OB', 'BA', 'BO', 'BO', 'ABO', -1),
        ('OB', 'BC', 'BO', 'BO', 'CBO', -1),
        ('OD', 'DA', 'DO', 'DO', 'ADO', -1),
        ('OD', 'DC', 'DO', 'DO', 'CDO', -1),
        ('BO', 'BA', 'BO', 'BO', 'ABO', 1),
        ('DO', 'DC', 'DO', 'DO', 'CDO', 1)
    ])
    val_d = sgn_d * 3 * m**2
    wrong_d = random.choice([v for v in [-val_d, val_d + 1, val_d - 1, val_d + 2, sgn_d * 2 * m**2] if v != val_d])
    vdc_da_1_d = fix_signs(r'\True $\overrightarrow{%s}\cdot\overrightarrow{%s}=%d$' % (u1d, u2d, val_d))
    vdc_da_1_s = fix_signs(r'$\overrightarrow{%s}\cdot\overrightarrow{%s}=%d$' % (u1d, u2d, wrong_d))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    tri_d = 'ABC' if seg_o == 'BO' else 'ADC'
    ob_calc = r'\dfrac{%d\sqrt{3}}{2}=%s' % (k, ob_str)
    if sgn_d == -1:
        lg_vdc_body = fix_signs(r'Vì $\triangle %s$ đều cạnh $%d$ nên $%s=%s$ và $\widehat{%s}=30^\circ$.\\ Ta có $\overrightarrow{%s}\cdot\overrightarrow{%s}=-\overrightarrow{%s}\cdot\overrightarrow{%s}=-\left|\overrightarrow{%s}\right|\cdot\left|\overrightarrow{%s}\right|\cdot\cos\widehat{%s}=-%s\cdot %s\cdot\cos 30^\circ=-%s\cdot %d\cdot\dfrac{\sqrt{3}}{2}=%d$.' % (tri_d, k, seg_o, ob_calc, ang_d, u1d, u2d, rev_u1d, u2d, rev_u1d, u2d, ang_d, seg_o, u2d, ob_str, k, val_d))
    else:
        lg_vdc_body = fix_signs(r'Vì $\triangle %s$ đều cạnh $%d$ nên $%s=%s$ và $\widehat{%s}=30^\circ$.\\ Ta có $\overrightarrow{%s}\cdot\overrightarrow{%s}=\left|\overrightarrow{%s}\right|\cdot\left|\overrightarrow{%s}\right|\cdot\cos\widehat{%s}=%s\cdot %s\cdot\cos 30^\circ=%s\cdot %d\cdot\dfrac{\sqrt{3}}{2}=%d$.' % (tri_d, k, seg_o, ob_calc, ang_d, u1d, u2d, u1d, u2d, ang_d, seg_o, u2d, ob_str, k, val_d))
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
    loigiai_nb_1 = ('Đúng. ' if '\\True' in nb_da_1 else 'Sai. ') + lg_nb_body + '\n' + tikz_code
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

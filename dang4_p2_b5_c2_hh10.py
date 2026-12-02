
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


def bt_dang4_p2_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('+-', '-').replace('- -', '+ ')
    def fmt_side(k):
        return 'a' if k == 1 else '%da' % k
    def fmt_a2(v):
        if v == 0:
            return '0'
        if v == 1:
            return 'a^2'
        if v == -1:
            return '-a^2'
        return '%da^2' % v
    m, n = random.choice([(1, 3), (1, 5), (2, 4), (2, 6), (3, 5)])
    h = random.choice([2, 3, 4])
    p = (m + n) // 2
    ad_str = fmt_side(m)
    bc_str = fmt_side(n)
    ab_str = fmt_side(h)
    ij_str = fmt_side(p)
    noidungcauhoi = r'Cho hình thang $ABCD$ vuông tại $A$ và $B$, biết $AD=%s$, $BC=%s$ và cạnh $AB=%s$. Xét tính đúng sai của các khẳng định sau:' % (ad_str, bc_str, ab_str)
    s = 4.5 / max(n, h)
    xD = m * s
    xC = n * s
    yA = h * s
    yI = 0.5 * h * s
    xJ = 0.5 * (m + n) * s
    tikz_code = (
    r'\begin{center}' + '\n'
    r'\begin{tikzpicture}[line width=1pt]' + '\n'
    r'\coordinate (A) at (0,%.2f);' % yA + '\n'
    r'\coordinate (B) at (0,0);' + '\n'
    r'\coordinate (C) at (%.2f,0);' % xC + '\n'
    r'\coordinate (D) at (%.2f,%.2f);' % (xD, yA) + '\n'
    r'\coordinate (I) at (0,%.2f);' % yI + '\n'
    r'\coordinate (J) at (%.2f,%.2f);' % (xJ, yI) + '\n'
    r'\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;' + '\n'
    r'\draw[line width=1pt] (B)--(D);' + '\n'
    r'\draw[line width=1pt] (I)--(J);' + '\n'
    r'\path (A)--(D) node[midway,above] {$%s$};' % ad_str + '\n'
    r'\path (B)--(C) node[midway,below] {$%s$};' % bc_str + '\n'
    r'\node[left] at (-0.5,%.2f) {$%s$};' % (yI, ab_str) + '\n'
    r'\foreach \p in {A,B,C,D,I,J} \fill (\p) circle (1.5pt);' + '\n'
    r'\node[above] at (A) {$A$};' + '\n'
    r'\node[below left] at (B) {$B$};' + '\n'
    r'\node[right] at (C) {$C$};' + '\n'
    r'\node[above] at (D) {$D$};' + '\n'
    r'\node[left] at (I) {$I$};' + '\n'
    r'\node[above right] at (J) {$J$};' + '\n'
    r'\end{tikzpicture}' + '\n'
    r'\end{center}'
    )
    val_a = -h**2
    wrong_a = random.choice([h**2, -2 * h**2, -h**2 + 1, -h**2 - 1])
    nb_da_1_d = fix_signs(r'\True $\overrightarrow{AB}\cdot\overrightarrow{BD}=%s$' % fmt_a2(val_a))
    nb_da_1_s = fix_signs(r'$\overrightarrow{AB}\cdot\overrightarrow{BD}=%s$' % fmt_a2(wrong_a))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    lg_nb_body = fix_signs(r'Tính $\overrightarrow{AB}\cdot\overrightarrow{BD}$, ta có $\overrightarrow{AB}\cdot\overrightarrow{BD}=\overrightarrow{AB}\cdot\left(\overrightarrow{BA}+\overrightarrow{AD}\right)=\overrightarrow{AB}\cdot\overrightarrow{BA}+\underbrace{\overrightarrow{AB}\cdot\overrightarrow{AD}}_{0}=\overrightarrow{AB}\cdot\overrightarrow{BA}=-\overrightarrow{AB}^2=-AB^2=%s$.' % fmt_a2(val_a))
    val_b = m * n
    wrong_b = random.choice([val_b - 1, val_b + 1, -val_b, 2 * val_b])
    th_da_1_d = fix_signs(r'\True $\overrightarrow{BC}\cdot\overrightarrow{BD}=%s$' % fmt_a2(val_b))
    th_da_1_s = fix_signs(r'$\overrightarrow{BC}\cdot\overrightarrow{BD}=%s$' % fmt_a2(wrong_b))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    lg_th_body = fix_signs(r'Tính $\overrightarrow{BC}\cdot\overrightarrow{BD}$, ta có $\overrightarrow{BC}\cdot\overrightarrow{BD}=BC\cdot BD\cdot\cos\left(\overrightarrow{BC},\overrightarrow{BD}\right)=BC\cdot BD\cdot\cos\widehat{DBC}=BC\cdot BD\cdot\cos\widehat{BDA}=BC\cdot BD\cdot\dfrac{AD}{BD}=BC\cdot AD=%s$ (trong đó $\widehat{DBC}=\widehat{BDA}$ vì là hai góc so le trong).' % fmt_a2(val_b))
    val_c = m * n - h**2
    wrong_c = random.choice([v for v in [-val_c, val_c - 1, val_c + 1, val_c - 2, val_c + 2, -h**2 - m * n] if v != val_c])
    vd_da_1_d = fix_signs(r'\True $\overrightarrow{AC}\cdot\overrightarrow{BD}=%s$' % fmt_a2(val_c))
    vd_da_1_s = fix_signs(r'$\overrightarrow{AC}\cdot\overrightarrow{BD}=%s$' % fmt_a2(wrong_c))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    lg_vd_body = fix_signs(r'Tính $\overrightarrow{AC}\cdot\overrightarrow{BD}$.\\ Ta có $\overrightarrow{AC}\cdot\overrightarrow{BD}=\left(\overrightarrow{AB}+\overrightarrow{BC}\right)\cdot\left(\overrightarrow{BA}+\overrightarrow{AD}\right)=\overrightarrow{AB}\cdot\overrightarrow{BA}+\overrightarrow{AB}\cdot\overrightarrow{AD}+\overrightarrow{BC}\cdot\overrightarrow{BA}+\overrightarrow{BC}\cdot\overrightarrow{AD}=-\overrightarrow{AB}^2+0+0+BC\cdot AD\cdot\cos 0^\circ=-AB^2+%s\cdot %s\cdot 1=-\left(%s\right)^2+%s=%s$.' % (bc_str, ad_str, ab_str, fmt_a2(val_b), fmt_a2(val_c)))
    val_d = n * p
    wrong_d = random.choice([-val_d, val_d - n, val_d + n, m * p])
    vdc_da_1_d = fix_signs(r'\True Gọi $I$, $J$ lần lượt là trung điểm của $AB$, $CD$. Khi đó $\overrightarrow{AC}\cdot\overrightarrow{IJ}=%s$' % fmt_a2(val_d))
    vdc_da_1_s = fix_signs(r'Gọi $I$, $J$ lần lượt là trung điểm của $AB$, $CD$. Khi đó $\overrightarrow{AC}\cdot\overrightarrow{IJ}=%s$' % fmt_a2(wrong_d))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    lg_vdc_body = fix_signs(r'Vì $I$, $J$ lần lượt là trung điểm của $AB$, $CD$ nên $IJ$ là đường trung bình của hình thang $ABCD$, suy ra $IJ\parallel BC$, $IJ\perp AB$ và $IJ=\dfrac{AD+BC}{2}=\dfrac{%s+%s}{2}=%s$.\\ Ta có $\overrightarrow{AC}\cdot\overrightarrow{IJ}=\left(\overrightarrow{AB}+\overrightarrow{BC}\right)\cdot\overrightarrow{IJ}=\overrightarrow{AB}\cdot\overrightarrow{IJ}+\overrightarrow{BC}\cdot\overrightarrow{IJ}=BC\cdot IJ\cdot\cos 0^\circ=%s\cdot %s\cdot 1=%s$.' % (ad_str, bc_str, ij_str, bc_str, ij_str, fmt_a2(val_d)))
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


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


def bt_dang11_p2_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('+-', '-').replace('- -', '+ ')
    verts = ['A', 'B', 'C']
    P, Q, R = random.sample(verts, 3)
    base_seg = ''.join(sorted([Q, R]))
    noidungcauhoi = r'Cho tam giác $ABC$ đều và đường cao $%sH$. Xét tính đúng sai của các khẳng định sau:' % (P,)
    X1, Y1, Z1 = random.sample(verts, 3)
    v1a = X1 + Y1
    v2a = X1 + Z1
    ang_name_a = Y1 + X1 + Z1
    wrong_a = random.choice([30, 45, 90, 120])
    nb_da_1_d = fix_signs(r'\True $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=60^\circ$' % (v1a, v2a))
    nb_da_1_s = fix_signs(r'$\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%d^\circ$' % (v1a, v2a, wrong_a))
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    lg_nb_body = fix_signs(r'Ta có $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\widehat{%s}=60^\circ$.' % (v1a, v2a, ang_name_a))
    v1b = random.choice([P + 'H', 'H' + P])
    v2b = random.choice([Q + R, R + Q])
    wrong_b = random.choice([0, 30, 60, 120, 180])
    th_da_1_d = fix_signs(r'\True $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=90^\circ$' % (v1b, v2b))
    th_da_1_s = fix_signs(r'$\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%d^\circ$' % (v1b, v2b, wrong_b))
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    lg_th_body = fix_signs(r'Ta có $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=90^\circ$ do $%sH\perp %s$.' % (v1b, v2b, P, base_seg))
    X3, Y3, Z3 = random.sample(verts, 3)
    v1c = X3 + Y3
    v2c = Z3 + X3
    v2c_rev = X3 + Z3
    wrong_c = random.choice([30, 60, 90, 150])
    vd_da_1_d = fix_signs(r'\True $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=120^\circ$' % (v1c, v2c))
    vd_da_1_s = fix_signs(r'$\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%d^\circ$' % (v1c, v2c, wrong_c))
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    lg_vd_body = fix_signs(r'Cách giải 1: Gọi $D$ là điểm đối xứng với $%s$ qua $%s$, ta có $\overrightarrow{%s}=\overrightarrow{%sD}$.\\ Khi đó $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\left(\overrightarrow{%s},\overrightarrow{%sD}\right)=\widehat{%s%sD}=120^\circ$.\\ Cách giải 2: Áp dụng tính chất $\left(\vec{a},\vec{b}\right)=180^\circ-\left(-\vec{a},\vec{b}\right)=180^\circ-\left(\vec{a},-\vec{b}\right)$, ta được:\\ $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\widehat{%s%s%s}=180^\circ-60^\circ=120^\circ$.' % (Z3, X3, v2c, X3, v1c, v2c, v1c, X3, Y3, X3, v1c, v2c, v1c, v2c_rev, Y3, X3, Z3))
    S4 = random.choice([Q, R])
    ph = P + 'H'
    hp = 'H' + P
    ps4 = P + S4
    s4p = S4 + P
    ang_d_name = S4 + P + 'H'
    mode_d = random.choice([1, 2, 3, 4])
    if mode_d == 1:
        v1d, v2d = ph, s4p
        val_d = 150
        wrong_d = random.choice([30, 60, 120, 130])
        lg_vdc_body = fix_signs(r'Ta có $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\widehat{%s}=180^\circ-30^\circ=150^\circ$.' % (v1d, v2d, ph, ps4, ang_d_name))
    elif mode_d == 2:
        v1d, v2d = hp, ps4
        val_d = 150
        wrong_d = random.choice([30, 60, 120, 130])
        lg_vdc_body = fix_signs(r'Ta có $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\left(\overrightarrow{%s},\overrightarrow{%s}\right)=180^\circ-\widehat{%s}=180^\circ-30^\circ=150^\circ$.' % (v1d, v2d, ph, ps4, ang_d_name))
    elif mode_d == 3:
        v1d, v2d = ph, ps4
        val_d = 30
        wrong_d = random.choice([60, 120, 130, 150])
        lg_vdc_body = fix_signs(r'Ta có $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\widehat{%s}=30^\circ$.' % (v1d, v2d, ang_d_name))
    else:
        v1d, v2d = hp, s4p
        val_d = 30
        wrong_d = random.choice([60, 120, 130, 150])
        lg_vdc_body = fix_signs(r'Ta có $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\left(\overrightarrow{%s},\overrightarrow{%s}\right)=\widehat{%s}=30^\circ$.' % (v1d, v2d, ph, ps4, ang_d_name))
    vdc_da_1_d = fix_signs(r'\True $\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%d^\circ$' % (v1d, v2d, val_d))
    vdc_da_1_s = fix_signs(r'$\left(\overrightarrow{%s},\overrightarrow{%s}\right)=%d^\circ$' % (v1d, v2d, wrong_d))
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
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

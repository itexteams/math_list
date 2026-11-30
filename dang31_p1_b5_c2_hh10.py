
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


def bt_dang31_p1_b5_c2_hh10(self):
    def fmt_shift(var_name, val):
        if val == 0:
            return var_name
        if val > 0:
            return '%s - %d' % (var_name, val)
        return '%s + %d' % (var_name, -val)
    def fmt_eq(c0, coef, expr):
        if coef == 1:
            return '%d + (%s) = 0' % (c0, expr)
        if coef == -1:
            return '%d - (%s) = 0' % (c0, expr)
        if coef > 0:
            return '%d + %d(%s) = 0' % (c0, coef, expr)
        return '%d - %d(%s) = 0' % (c0, -coef, expr)
    lisdang = ['1', '2', '3', '4']
    dang = random.choice(lisdang)
    tri_list = [
        ('A', 'B', 'C'),
        ('M', 'N', 'P'),
        ('D', 'E', 'F')
    ]
    P1, P2, P3 = random.choice(tri_list)
    if dang == '1':
        axis_name = 'Oy'
        right_pt = P1
        while True:
            x1 = random.choice([-3, -2, -1, 1, 2, 3])
            y1 = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
            ux = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            uy = random.choice([-2, -1, 1, 2])
            if (ux * x1) % uy == 0:
                ans = y1 + (ux * x1) // uy
                if ans != 0 and abs(ans) <= 15:
                    break
        x2, y2 = x1 + ux, y1 + uy
        pt_form = '%s(0;y)' % P3
        vec_base = '\\overrightarrow{%s%s}' % (P1, P2)
        vec_var = '\\overrightarrow{%s%s}' % (P1, P3)
        shift_str = fmt_shift('y', y1)
        vec_var_coord = '(%d;%s)' % (-x1, shift_str)
        eq_str = fmt_eq(ux * (-x1), uy, shift_str)
        sol_var = 'y = %d' % ans
        da = '$%s(0;%d)$' % (P3, ans)
        s = [
            '$%s(%d;0)$' % (P3, ans),
            '$%s(%d;0)$' % (P3, -ans),
            '$%s(0;%d)$' % (P3, -ans)
        ]
    elif dang == '2':
        axis_name = 'Ox'
        right_pt = P1
        while True:
            x1 = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
            y1 = random.choice([-3, -2, -1, 1, 2, 3])
            ux = random.choice([-2, -1, 1, 2])
            uy = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            if (uy * y1) % ux == 0:
                ans = x1 + (uy * y1) // ux
                if ans != 0 and abs(ans) <= 15:
                    break
        x2, y2 = x1 + ux, y1 + uy
        pt_form = '%s(x;0)' % P3
        vec_base = '\\overrightarrow{%s%s}' % (P1, P2)
        vec_var = '\\overrightarrow{%s%s}' % (P1, P3)
        shift_str = fmt_shift('x', x1)
        vec_var_coord = '(%s;%d)' % (shift_str, -y1)
        eq_str = fmt_eq(uy * (-y1), ux, shift_str)
        sol_var = 'x = %d' % ans
        da = '$%s(%d;0)$' % (P3, ans)
        s = [
            '$%s(0;%d)$' % (P3, ans),
            '$%s(%d;0)$' % (P3, -ans),
            '$%s(0;%d)$' % (P3, -ans)
        ]
    elif dang == '3':
        axis_name = 'Oy'
        right_pt = P2
        while True:
            x2 = random.choice([-3, -2, -1, 1, 2, 3])
            y2 = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
            ux = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            uy = random.choice([-2, -1, 1, 2])
            if (ux * x2) % uy == 0:
                ans = y2 + (ux * x2) // uy
                if ans != 0 and abs(ans) <= 15:
                    break
        x1, y1 = x2 + ux, y2 + uy
        pt_form = '%s(0;y)' % P3
        vec_base = '\\overrightarrow{%s%s}' % (P2, P1)
        vec_var = '\\overrightarrow{%s%s}' % (P2, P3)
        shift_str = fmt_shift('y', y2)
        vec_var_coord = '(%d;%s)' % (-x2, shift_str)
        eq_str = fmt_eq(ux * (-x2), uy, shift_str)
        sol_var = 'y = %d' % ans
        da = '$%s(0;%d)$' % (P3, ans)
        s = [
            '$%s(%d;0)$' % (P3, ans),
            '$%s(%d;0)$' % (P3, -ans),
            '$%s(0;%d)$' % (P3, -ans)
        ]
    else:
        axis_name = 'Ox'
        right_pt = P2
        while True:
            x2 = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
            y2 = random.choice([-3, -2, -1, 1, 2, 3])
            ux = random.choice([-2, -1, 1, 2])
            uy = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            if (uy * y2) % ux == 0:
                ans = x2 + (uy * y2) // ux
                if ans != 0 and abs(ans) <= 15:
                    break
        x1, y1 = x2 + ux, y2 + uy
        pt_form = '%s(x;0)' % P3
        vec_base = '\\overrightarrow{%s%s}' % (P2, P1)
        vec_var = '\\overrightarrow{%s%s}' % (P2, P3)
        shift_str = fmt_shift('x', x2)
        vec_var_coord = '(%s;%d)' % (shift_str, -y2)
        eq_str = fmt_eq(uy * (-y2), ux, shift_str)
        sol_var = 'x = %d' % ans
        da = '$%s(%d;0)$' % (P3, ans)
        s = [
            '$%s(0;%d)$' % (P3, ans),
            '$%s(%d;0)$' % (P3, -ans),
            '$%s(0;%d)$' % (P3, -ans)
        ]
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    noidungcauhoi = 'Trong mặt phẳng $Oxy$, cho hai điểm $%s(%d;%d)$, $%s(%d;%d)$. Tìm tọa độ điểm $%s$ trên trục $%s$ sao cho tam giác $%s%s%s$ vuông tại $%s$.' % (
        P1, x1, y1, P2, x2, y2, P3, axis_name, P1, P2, P3, right_pt
    )
    loigiai = (
        'Ta có $%s \\in %s \\Leftrightarrow %s$ nên $%s = (%d;%d)$, $%s = %s$.\\\\\n'
        'Ba điểm $%s, %s, %s$ tạo thành một tam giác vuông tại $%s \\Leftrightarrow \\begin{cases} %s \\neq \\vec{0} \\\\ %s \\neq \\vec{0} \\\\ %s \\perp %s \\end{cases} \\Leftrightarrow %s \\cdot %s = 0 \\Leftrightarrow %s \\Leftrightarrow %s$.\\\\\n'
        'Vậy %s.'
    ) % (
        P3, axis_name, pt_form, vec_base, ux, uy, vec_var, vec_var_coord,
        P1, P2, P3, right_pt, vec_base, vec_var, vec_base, vec_var, vec_base, vec_var, eq_str, sol_var,
        da
    )
    da_d = ('\\True ' + str(da))
    da_s1 = str(das1)
    da_s2 = str(das2)
    da_s3 = str(das3)
    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+ 
        '\\choice \n'
        '{'+str(list_1[1])+'}\n'
        '{'+str(list_1[2])+'}\n'
        '{'+str(list_1[3])+'}\n'
        '{'+str(list_1[0])+'}\n'
        '\\loigiai{'+str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content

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


def bt_dang23_p4_b4_c2_hh10(self):
    def fmt_vec_ij(vx, vy):
        parts = []
        if vx != 0:
            if vx == 1:
                parts.append('\\overrightarrow{i}')
            elif vx == -1:
                parts.append('-\\overrightarrow{i}')
            else:
                parts.append('%s\\overrightarrow{i}' % vx)
        if vy != 0:
            if not parts:
                if vy == 1:
                    parts.append('\\overrightarrow{j}')
                elif vy == -1:
                    parts.append('-\\overrightarrow{j}')
                else:
                    parts.append('%s\\overrightarrow{j}' % vy)
            else:
                if vy == 1:
                    parts.append(' + \\overrightarrow{j}')
                elif vy == -1:
                    parts.append(' - \\overrightarrow{j}')
                elif vy > 0:
                    parts.append(' + %s\\overrightarrow{j}' % vy)
                else:
                    parts.append(' - %s\\overrightarrow{j}' % abs(vy))
        return ''.join(parts)

    def fmt_comb(p, q, v1, v2):
        if p == 1:
            s1 = '\\overrightarrow{%s}' % v1
        elif p == -1:
            s1 = '-\\overrightarrow{%s}' % v1
        else:
            s1 = '%s\\overrightarrow{%s}' % (p, v1)
        if q == 1:
            s2 = ' + \\overrightarrow{%s}' % v2
        elif q == -1:
            s2 = ' - \\overrightarrow{%s}' % v2
        elif q > 0:
            s2 = ' + %s\\overrightarrow{%s}' % (q, v2)
        else:
            s2 = ' - %s\\overrightarrow{%s}' % (abs(q), v2)
        return s1 + s2

    def fmt_num(val):
        return ('(%s)' % val) if val < 0 else str(val)

    def fmt_lin_calc(p, val1, q, val2):
        term1 = '%s \\cdot %s' % (p, fmt_num(val1))
        if q > 0:
            term2 = ' + %s \\cdot %s' % (q, fmt_num(val2))
        else:
            term2 = ' - %s \\cdot %s' % (abs(q), fmt_num(val2))
        return term1 + term2

    # Sinh ngẫu nhiên tọa độ vectơ a (có thể khuyết một thành phần như chỉ theo i hoặc j)
    nonzero_pool = [k for k in range(-6, 7) if k != 0]
    mode_a = random.choice(['only_i', 'only_j', 'both'])
    if mode_a == 'only_i':
        xa = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
        ya = 0
    elif mode_a == 'only_j':
        xa = 0
        ya = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
    else:
        xa = random.choice(nonzero_pool)
        ya = random.choice(nonzero_pool)

    while True:
        xb = random.choice([k for k in range(-8, 9) if k != 0])
        yb = random.choice([k for k in range(-8, 9) if k != 0])
        if (xb, yb) != (xa, ya) and (xb, yb) != (-xa, -ya):
            break

    # Hệ số tổ hợp tuyến tính m = p*a + q*b
    p = random.choice([k for k in range(-4, 5) if k != 0 and k != 1 and k != -1])
    q = random.choice([k for k in range(-4, 5) if k != 0])
    while (p * xa + q * xb == 0) and (p * ya + q * yb == 0):
        q = random.choice([k for k in range(-4, 5) if k != 0])

    xm = p * xa + q * xb
    ym = p * ya + q * yb

    str_a_ij = fmt_vec_ij(xa, ya)
    str_b_ij = fmt_vec_ij(xb, yb)
    str_comb = fmt_comb(p, q, 'a', 'b')

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Trong mặt phẳng tọa độ $Oxy$ cho $\\overrightarrow{a} = %s$, $\\overrightarrow{b} = %s$. \\\\ \n'
        'a) Tìm tọa độ của vectơ $\\overrightarrow{a}$ và $\\overrightarrow{b}$. \\\\ \n'
        'b) Tìm tọa độ của vectơ $\\overrightarrow{m} = %s$. \n'
        % (str_a_ij, str_b_ij, str_comb)
    )

    # Biểu diễn đầy đủ a = xa*i + ya*j nếu có thành phần bằng 0
    if xa == 0 or ya == 0:
        part_j_full = ('+ %s\\overrightarrow{j}' % ya) if ya >= 0 else ('- %s\\overrightarrow{j}' % abs(ya))
        str_a_full = '%s\\overrightarrow{i} %s' % (xa, part_j_full)
        giai_a_vec_a = 'Ta có $\\overrightarrow{a} = %s = %s$ nên $\\overrightarrow{a} = (%s; %s)$.' % (
            str_a_ij, str_a_full, xa, ya
        )
    else:
        giai_a_vec_a = 'Ta có $\\overrightarrow{a} = %s$ nên $\\overrightarrow{a} = (%s; %s)$.' % (
            str_a_ij, xa, ya
        )

    calc_x = fmt_lin_calc(p, xa, q, xb)
    calc_y = fmt_lin_calc(p, ya, q, yb)

    # Nội dung lời giải chi tiết
    loigiai = (
        'a) %s \\\\ \n'
        '\\hspace*{1cm} Vì $\\overrightarrow{b} = %s$ nên $\\overrightarrow{b} = (%s; %s)$. \\\\ \n'
        'b) Với $\\overrightarrow{a} = (%s; %s)$ và $\\overrightarrow{b} = (%s; %s)$, ta có: \\\\ \n'
        '\\hspace*{1cm} $\\overrightarrow{m} = %s = \\left(%s; \\, %s\\right) = (%s; %s)$. \\\\ \n'
        'Vậy $\\overrightarrow{m} = (%s; %s)$.'
        % (
            giai_a_vec_a,
            str_b_ij, xb, yb,
            xa, ya, xb, yb,
            str_comb, calc_x, calc_y, xm, ym,
            xm, ym,
        )
    )

    # Xuất câu hỏi tự luận chuẩn cấu trúc dang1_p4_b1_c1_ds12.py
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+
        '\\loigiai{ \n'
        +str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content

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
    QApplication, QWidget, QMainWindow, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QWidget, QMainWindow, QVBoxLayout, QHBoxLayout,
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


def bt_dang86_p2_b3_c1_hh12(self):
    def fmt_pt(pt):
        return '(%s; %s; %s)' % (pt[0], pt[1], pt[2])

    nonzero = [-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6]
    while True:
        A = (randint(-6, 6), randint(-6, 6), randint(-6, 6))
        B = (randint(-6, 6), randint(-6, 6), randint(-6, 6))
        C = (random.choice(nonzero), random.choice(nonzero), random.choice(nonzero))

        # Trung điểm I của AC nguyên và khác 0 ở cả 3 tọa độ
        if any((A[i] + C[i]) % 2 != 0 for i in range(3)):
            continue
        I = tuple((A[i] + C[i]) // 2 for i in range(3))
        if any(v == 0 for v in I):
            continue

        ab = tuple(B[i] - A[i] for i in range(3))
        ac = tuple(C[i] - A[i] for i in range(3))
        if ab == (0, 0, 0):
            continue
        cross = (
            ab[1] * ac[2] - ab[2] * ac[1],
            ab[2] * ac[0] - ab[0] * ac[2],
            ab[0] * ac[1] - ab[1] * ac[0],
        )
        if cross == (0, 0, 0):
            continue

        D = tuple(A[i] + C[i] - B[i] for i in range(3))
        D_alt = tuple(A[i] + B[i] - C[i] for i in range(3))
        if D == D_alt:
            continue
        break

    ax_b = random.choice(['Ox', 'Oy', 'Oz'])
    if ax_b == 'Ox':
        Cp_true = (C[0], 0, 0)
        Cp_false = (0, C[1], C[2])
    elif ax_b == 'Oy':
        Cp_true = (0, C[1], 0)
        Cp_false = (C[0], 0, C[2])
    else:
        Cp_true = (0, 0, C[2])
        Cp_false = (C[0], C[1], 0)

    pl_d = random.choice(['(Oxy)', '(Oyz)', '(Oxz)'])
    if pl_d == '(Oxy)':
        M_true = (I[0], I[1], 0)
        M_false_cands = [(I[0], 0, I[2]), (0, I[1], I[2]), (-I[0], -I[1], 0)]
    elif pl_d == '(Oyz)':
        M_true = (0, I[1], I[2])
        M_false_cands = [(I[0], I[1], 0), (I[0], 0, I[2]), (0, -I[1], -I[2])]
    else:
        M_true = (I[0], 0, I[2])
        M_false_cands = [(I[0], I[1], 0), (0, I[1], I[2]), (-I[0], 0, -I[2])]
    M_false = random.choice([pt for pt in M_false_cands if pt != M_true])

    num_true = random.choice([1, 2, 2, 3])
    flags = [True] * num_true + [False] * (4 - num_true)
    random.shuffle(flags)
    flag_a, flag_b, flag_c, flag_d = flags

    # a) Tọa độ AB
    ab_false = (-ab[0], -ab[1], -ab[2])
    ab_stmt = ab if flag_a else ab_false
    da_a = ('\\True ' if flag_a else '') + '$\\overrightarrow{AB} = %s$' % fmt_pt(ab_stmt)

    # b) Hình chiếu C lên trục
    Cp_stmt = Cp_true if flag_b else Cp_false
    da_b = ('\\True ' if flag_b else '') + 'Hình chiếu của $C$ lên trục $%s$ là $C\'%s$' % (ax_b, fmt_pt(Cp_stmt))

    # c) Hình bình hành ABCD
    D_stmt = D if flag_c else D_alt
    da_c = ('\\True ' if flag_c else '') + 'Biết tứ giác $ABCD$ là hình bình hành. Tọa độ điểm $D$ là $%s$' % fmt_pt(D_stmt)

    # d) Min MA.MC trên mặt phẳng tọa độ
    M_stmt = M_true if flag_d else M_false
    da_d = ('\\True ' if flag_d else '') + 'Điểm $M$ thuộc $%s$ sao cho tích vô hướng $\\overrightarrow{MA} \\cdot \\overrightarrow{MC}$ nhỏ nhất. Khi đó $M%s$' % (pl_d, fmt_pt(M_stmt))

    noidungcauhoi = (
        'Trong không gian $Oxyz$, cho ba điểm $A%s$, $B%s$, $C%s$.'
    ) % (fmt_pt(A), fmt_pt(B), fmt_pt(C))

    loigiai = (
        '\\textbf{a) %s.} Ta có $\\overrightarrow{AB} = (%s - %s; %s - %s; %s - %s) = %s$.\\\\ \n'
        '\\textbf{b) %s.} Hình chiếu vuông góc của điểm $C%s$ lên trục $%s$ là $C\'%s$.\\\\ \n'
        '\\textbf{c) %s.} Tứ giác $ABCD$ là hình bình hành $\\Leftrightarrow \\overrightarrow{AB} = \\overrightarrow{DC} \\Leftrightarrow D%s$.\\\\ \n'
        '\\textbf{d) %s.} Gọi $I$ là trung điểm của $AC \\Rightarrow I%s$.\\\\ \n'
        'Ta có $\\overrightarrow{MA} \\cdot \\overrightarrow{MC} = (\\overrightarrow{MI} + \\overrightarrow{IA}) \\cdot (\\overrightarrow{MI} + \\overrightarrow{IC}) = MI^2 - IA^2 = MI^2 - \\dfrac{AC^2}{4}$.\\\\ \n'
        'Do đó $\\overrightarrow{MA} \\cdot \\overrightarrow{MC}$ nhỏ nhất khi $MI$ nhỏ nhất, tức $M$ là hình chiếu vuông góc của $I$ lên mặt phẳng $%s$.\\\\ \n'
        'Suy ra $M%s$.'
    ) % (
        'Đúng' if flag_a else 'Sai', B[0], A[0], B[1], A[1], B[2], A[2], fmt_pt(ab),
        'Đúng' if flag_b else 'Sai', fmt_pt(C), ax_b, fmt_pt(Cp_true),
        'Đúng' if flag_c else 'Sai', fmt_pt(D),
        'Đúng' if flag_d else 'Sai', fmt_pt(I),
        pl_d, fmt_pt(M_true)
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(da_a) + '}\n'
        '{' + str(da_b) + '}\n'
        '{' + str(da_c) + '}\n'
        '{' + str(da_d) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('--', '+').replace('- -', '+ ').replace('\\frac', '\\dfrac')
    return content

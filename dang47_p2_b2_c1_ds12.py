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


def bt_dang47_p2_b2_c1_ds12(self):
    t_sym = sp.Symbol('t')

    # Random tham số sao cho v(t) = -m*(t - p)^2 + m*r^2 = -m*t^2 + 2*m*p*t + m*(r^2 - p^2)
    m = random.choice([1, 2, 2, 3])
    p = random.choice([2, 3, 3, 4])
    r = p + random.choice([1, 2])
    c1 = Rational(-m, 3)
    c2 = m * p
    c3 = m * (r**2 - p**2)

    s_expr = c1 * t_sym**3 + c2 * t_sym**2 + c3 * t_sym
    v_expr = sp.expand(sp.diff(s_expr, t_sym))
    a_expr = sp.expand(sp.diff(v_expr, t_sym))

    s_tex = latex(s_expr)
    v_tex = latex(v_expr)
    a_tex = latex(a_expr)

    t_stop = p + r
    t_neg = p - r  # < 0
    v_max = m * (r**2)

    # Thời điểm t_a để tính vận tốc
    t_a = random.choice([i for i in range(1, p + 3)])
    v_a = int(v_expr.subs(t_sym, t_a))
    v_a_wrong = v_a + random.choice([-4, -2, 2, 4])
    if v_a_wrong <= 0 or v_a_wrong == v_a:
        v_a_wrong = v_a + 2

    # Thời điểm sai khi vật dừng
    t_stop_wrong = random.choice([p, t_stop - 1, t_stop + 1])

    # Thời điểm t_c != p để tính gia tốc khác 0
    t_c = random.choice([i for i in range(1, p + 3) if i != p])
    acc_c = int(a_expr.subs(t_sym, t_c))
    acc_c_wrong = -acc_c

    # Khoảng thời gian [0; T] chứa t = p
    T_val = p + random.choice([1, 2])
    v_T = int(v_expr.subs(t_sym, T_val))
    v_0 = int(v_expr.subs(t_sym, 0))
    v_max_wrong = v_T if v_T != v_max else (v_max - 2)

    noidungcauhoi = (
        'Một vật chuyển động theo quy luật $S(t) = %s,\\ (t \\ge 0)$ với $t$ (giây) là khoảng thời gian tính từ lúc vật bắt đầu chuyển động và $S$ (mét) là quãng đường vật chuyển động trong thời gian đó.'
        % s_tex
    )

    # Ý a: Vận tốc tại thời điểm t_a
    a_da_d = '\\True Vận tốc của chất điểm tại thời điểm $t = %s\\text{ (s)}$ là $%s\\text{ (m/s)}$' % (str(t_a), str(v_a))
    a_da_s = 'Vận tốc của chất điểm tại thời điểm $t = %s\\text{ (s)}$ là $%s\\text{ (m/s)}$' % (str(t_a), str(v_a_wrong))
    list_a = [a_da_d, a_da_s]
    lg_a_base = (
        'Phương trình vận tốc của vật là $v(t) = S\'(t) = %s$.\\\\\n'
        'Tại thời điểm $t = %s\\text{ (s)}$, vận tốc của chất điểm là $v(%s) = %s\\text{ (m/s)}$.'
        % (v_tex, str(t_a), str(t_a), str(v_a))
    )
    list_lg_a = [lg_a_base + ' Mệnh đề đúng.', lg_a_base + ' Do đó không phải $%s\\text{ (m/s)}$. Mệnh đề sai.' % str(v_a_wrong)]

    # Ý b: Thời điểm vật đứng yên (v(t) = 0)
    b_da_d = '\\True Vật chuyển động sau $%s\\text{ (s)}$ thì đứng yên' % str(t_stop)
    b_da_s = 'Vật chuyển động sau $%s\\text{ (s)}$ thì đứng yên' % str(t_stop_wrong)
    list_b = [b_da_d, b_da_s]
    lg_b_base = (
        'Vật đứng yên khi $v(t) = 0 \\Leftrightarrow %s = 0 \\Leftrightarrow \\left[\\begin{array}{l} t = %s\\text{ (thỏa mãn } t \\ge 0\\text{)} \\\\ t = %s\\text{ (loại)} \\end{array}\\right.$.\\\\\n'
        'Vậy vật chuyển động sau $%s\\text{ (s)}$ thì đứng yên.'
        % (v_tex, str(t_stop), str(t_neg), str(t_stop))
    )
    list_lg_b = [lg_b_base + ' Mệnh đề đúng.', lg_b_base + ' Do đó không phải $%s\\text{ (s)}$. Mệnh đề sai.' % str(t_stop_wrong)]

    # Ý c: Gia tốc tại thời điểm t_c
    c_da_d = '\\True Gia tốc của chất điểm tại thời điểm $t = %s\\text{ (s)}$ là $%s\\text{ (m/s}^2\\text{)}$' % (str(t_c), str(acc_c))
    c_da_s = 'Gia tốc của chất điểm tại thời điểm $t = %s\\text{ (s)}$ là $%s\\text{ (m/s}^2\\text{)}$' % (str(t_c), str(acc_c_wrong))
    list_c = [c_da_d, c_da_s]
    lg_c_base = (
        'Phương trình gia tốc của vật là $a(t) = v\'(t) = %s$.\\\\\n'
        'Tại thời điểm $t = %s\\text{ (s)}$, gia tốc của chất điểm là $a(%s) = %s\\text{ (m/s}^2\\text{)}$.'
        % (a_tex, str(t_c), str(t_c), str(acc_c))
    )
    list_lg_c = [lg_c_base + ' Mệnh đề đúng.', lg_c_base + ' Do đó không phải $%s\\text{ (m/s}^2\\text{)}$. Mệnh đề sai.' % str(acc_c_wrong)]

    # Ý d: Vận tốc lớn nhất trên đoạn [0; T]
    d_da_d = '\\True Trong khoảng thời gian $%s$ giây, kể từ lúc bắt đầu chuyển động, vận tốc lớn nhất của chất điểm là $%s\\text{ (m/s)}$' % (str(T_val), str(v_max))
    d_da_s = 'Trong khoảng thời gian $%s$ giây, kể từ lúc bắt đầu chuyển động, vận tốc lớn nhất của chất điểm là $%s\\text{ (m/s)}$' % (str(T_val), str(v_max_wrong))
    list_d = [d_da_d, d_da_s]
    lg_d_base = (
        'Xét hàm số $v(t) = %s$ trên đoạn $[0;%s]$.\\\\\n'
        'Ta có $v\'(t) = %s = 0 \\Leftrightarrow t = %s \\in [0;%s]$.\\\\\n'
        'Tính các giá trị: $v(0) = %s$, $v(%s) = %s$, $v(%s) = %s$.\\\\\n'
        'Suy ra $\\max\\limits_{[0;%s]} v(t) = %s\\text{ (m/s)}$ tại $t = %s\\text{ (s)}$.'
        % (v_tex, str(T_val), a_tex, str(p), str(T_val), str(v_0), str(p), str(v_max), str(T_val), str(v_T), str(T_val), str(v_max), str(p))
    )
    list_lg_d = [lg_d_base + ' Mệnh đề đúng.', lg_d_base + ' Do đó vận tốc lớn nhất không phải $%s\\text{ (m/s)}$. Mệnh đề sai.' % str(v_max_wrong)]

    # Chọn tổ hợp sao cho 1 <= số ý đúng <= 3
    while True:
        ia = random.choice([0, 1])
        ib = random.choice([0, 1])
        ic = random.choice([0, 1])
        id_ = random.choice([0, 1])
        answers = [list_a[ia], list_b[ib], list_c[ic], list_d[id_]]
        true_count = sum('\\True' in ans for ans in answers)
        if 1 <= true_count <= 3:
            break

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choiceTFn \n'
        '{' + str(list_a[ia]) + '}\n'
        '{' + str(list_b[ib]) + '}\n'
        '{' + str(list_c[ic]) + '}\n'
        '{' + str(list_d[id_]) + '}\n'
        '\\loigiai{ \n'
        '\\begin{enumEX}[a)]{1} \n'
        '\\item ' + str(list_lg_a[ia]) + '\n'
        '\\item ' + str(list_lg_b[ib]) + '\n'
        '\\item ' + str(list_lg_c[ic]) + '\n'
        '\\item ' + str(list_lg_d[id_]) + '\n'
        '\\end{enumEX}\n}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

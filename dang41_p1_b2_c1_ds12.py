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


def bt_dang41_p1_b2_c1_ds12(self):
    # Random đoạn [-k; 3k] và hai giá trị phân số y_max in (2; 3), y_min in (-3; -2) khớp vị trí đồ thị
    k = random.choice([1, 1, 2])
    x_left = -k
    x_min_pt = 2 * k
    x_right = 3 * k

    top_pool = [
        Rational(5, 2), Rational(7, 3), Rational(8, 3), Rational(9, 4),
        Rational(11, 4), Rational(11, 5), Rational(12, 5), Rational(13, 6), Rational(17, 6),
    ]
    bot_pool = [
        Rational(-5, 2), Rational(-7, 3), Rational(-8, 3), Rational(-9, 4),
        Rational(-11, 4), Rational(-11, 5), Rational(-12, 5), Rational(-13, 6), Rational(-17, 6),
    ]

    y_max = random.choice(top_pool)
    y_min = random.choice(bot_pool)

    y_max_tex = latex(y_max)
    y_min_tex = latex(y_min)

    # Hình vẽ TikZ cố định tọa độ điểm, giữ nguyên hình dạng 100% ảnh gốc
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[dotted] (-1.8,-2.8) grid (3.8,2.9);\n'
        '\\draw[line width=1pt, ->] (-1.9,0)--(4.0,0) node[above] {$x$};\n'
        '\\draw[line width=1pt, ->] (0,-2.9)--(0,3.1) node[left] {$y$};\n'
        '\\draw[line width=1pt, dashed] (-1,2.17)--(0,2.17);\n'
        '\\draw[line width=1pt, dashed] (2,0)--(2,-2.33)--(0,-2.33);\n'
        '\\draw[line width=1pt, dashed] (3,0)--(3,-1.45);\n'
        '\\draw[line width=1pt] (-1,2.17) .. controls (-0.65,1.35) and (-0.25,0.45) .. (0,0)\n'
        '  .. controls (0.45,-0.80) and (1.20,-2.33) .. (2,-2.33)\n'
        '  .. controls (2.45,-2.33) and (2.82,-1.85) .. (3,-1.45);\n'
        '\\fill (0,0) circle (1pt) node[below left] {$O$};\n'
        '\\fill (-1,0) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (2,0) circle (1pt) node[above] {$%s$};\n'
        '\\fill (3,0) circle (1pt) node[above] {$%s$};\n'
        '\\fill (0,2.17) circle (1pt) node[right] {$%s$};\n'
        '\\fill (0,-2.33) circle (1pt) node[left] {$%s$};\n'
        '\\fill (-1,2.17) circle (1pt) (2,-2.33) circle (1pt) (3,-1.45) circle (1pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(x_left), str(x_min_pt), str(x_right), y_max_tex, y_min_tex)
    )

    mode = random.choice(['min', 'min', 'max'])
    if mode == 'min':
        ask_word = 'nhỏ nhất'
        kq = y_min
        candidates = [
            y_max,
            Rational(x_min_pt),
            Rational(y_min, 2),
            -y_min,
            Rational(x_left),
            Rational(y_max, 2),
        ]
        x_ans = x_min_pt
    else:
        ask_word = 'lớn nhất'
        kq = y_max
        candidates = [
            y_min,
            Rational(x_left),
            Rational(y_max, 2),
            -y_max,
            Rational(x_min_pt),
            Rational(y_min, 2),
        ]
        x_ans = x_left

    distractors = []
    for val in candidates:
        if val != kq and val not in distractors:
            distractors.append(val)
    selected_wrong = distractors[:3]

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hàm số $y = f(x)$ liên tục trên đoạn $[%s;%s]$ và có đồ thị như hình vẽ bên. '
        'Giá trị %s của hàm số $y = f(x)$ trên đoạn $[%s;%s]$ bằng\n'
        '%s\n'
        % (str(x_left), str(x_right), ask_word, str(x_left), str(x_right), hinh_ve)
    )

    # Các phương án (không có dấu chấm ở cuối, 4 phương án phân biệt)
    da_d = '\\True $%s$' % latex(kq)
    da_s1 = '$%s$' % latex(selected_wrong[0])
    da_s2 = '$%s$' % latex(selected_wrong[1])
    da_s3 = '$%s$' % latex(selected_wrong[2])

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Quan sát đồ thị hàm số $y = f(x)$ trên đoạn $[%s;%s]$, ta thấy:\\\\\n'
        '- Trên đoạn $[%s;%s]$, hàm số nghịch biến trên $(%s;%s)$ và đồng biến trên $(%s;%s)$.\\\\\n'
        '- Điểm cao nhất của đồ thị trên đoạn $[%s;%s]$ có tung độ là $%s$ (tại $x = %s$) và điểm thấp nhất của đồ thị trên đoạn $[%s;%s]$ có tung độ là $%s$ (tại $x = %s$).\\\\\n'
        'Vậy giá trị %s của hàm số $y = f(x)$ trên đoạn $[%s;%s]$ bằng $%s$ (đạt được tại $x = %s$).'
        % (
            str(x_left), str(x_right),
            str(x_left), str(x_right), str(x_left), str(x_min_pt), str(x_min_pt), str(x_right),
            str(x_left), str(x_right), y_max_tex, str(x_left),
            str(x_left), str(x_right), y_min_tex, str(x_min_pt),
            ask_word, str(x_left), str(x_right), latex(kq), str(x_ans),
        )
    )

    # Xuất câu trắc nghiệm
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choice \n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '{' + str(list_1[0]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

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


def bt_dang40_p1_b2_c1_ds12(self):
    # Random nhãn hoành độ đoạn [-a; a] với điểm cực trị bên trong tại -b, 0, b (a = 2b)
    b = random.choice([1, 2])
    a = 2 * b

    # Random các tung độ sao cho y1 > y2 > y3 > 0 > y4 > y5, khớp 100% thứ tự độ cao trên hình
    y3 = random.choice([1, 2])
    y2 = y3 + random.choice([1, 2])
    y1 = y2 + random.choice([1, 2, 3])
    y4 = random.choice([-1, -2, -3])
    y5 = y4 - random.choice([1, 2])
    y_top = y1 + 1

    M_val = y1
    m_val = y5

    # Hình vẽ TikZ cố định tọa độ điểm, mô phỏng đúng 100% hình dạng đồ thị trong ảnh
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-2.6,0)--(2.7,0) node[below] {$x$};\n'
        '\\draw[line width=1pt, ->] (0,-2.5)--(0,4.5) node[right] {$y$};\n'
        '\\draw[line width=1pt, dashed] (-2,0)--(-2,3)--(0,3);\n'
        '\\draw[line width=1pt, dashed] (-1,0)--(-1,-1)--(0,-1);\n'
        '\\draw[line width=1pt, dashed] (1,0)--(1,-2)--(0,-2);\n'
        '\\draw[line width=1pt, dashed] (2,0)--(2,2)--(0,2);\n'
        '\\draw[line width=1pt] (-2.16,4.10) .. controls (-2.10,3.69) and (-2.05,3.34) .. (-2,3)\n'
        '  .. controls (-1.65,0.60) and (-1.35,-1) .. (-1,-1)\n'
        '  .. controls (-0.65,-1) and (-0.35,1) .. (0,1)\n'
        '  .. controls (0.35,1) and (0.65,-2) .. (1,-2)\n'
        '  .. controls (1.35,-2) and (1.70,0.10) .. (2,2)\n'
        '  .. controls (2.06,2.38) and (2.12,2.76) .. (2.20,3.27);\n'
        '\\fill (0,0) circle (1pt) node[below left] {$O$};\n'
        '\\fill (-2,0) circle (1pt) node[below] {$-%s$};\n'
        '\\fill (-1,0) circle (1pt) node[above] {$-%s$};\n'
        '\\fill (1,0) circle (1pt) node[above] {$%s$};\n'
        '\\fill (2,0) circle (1pt) node[below] {$%s$};\n'
        '\\fill (0,4) circle (1pt) node[left] {$%s$};\n'
        '\\fill (0,3) circle (1pt) node[left] {$%s$};\n'
        '\\fill (0,2) circle (1pt) node[left] {$%s$};\n'
        '\\fill (0,1) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (0,-1) circle (1pt) node[left] {$%s$};\n'
        '\\fill (0,-2) circle (1pt) node[left] {$%s$};\n'
        '\\fill (-2,3) circle (1pt) (-1,-1) circle (1pt) (1,-2) circle (1pt) (2,2) circle (1pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (
            str(a), str(b), str(b), str(a),
            str(y_top), str(y1), str(y2), str(y3), str(y4), str(y5),
        )
    )

    mode = random.choice(['diff', 'diff', 'sum'])
    if mode == 'diff':
        expr_tex = 'M - m'
        kq = M_val - m_val
        calc_tex = '%s - (%s) = %s' % (str(M_val), str(m_val), str(kq))
        candidates = [
            M_val + m_val,
            y2 - y5,
            y1 - y4,
            y3 - y5,
            y2 - y4,
            M_val,
            abs(m_val),
        ]
    else:
        expr_tex = 'M + m'
        kq = M_val + m_val
        calc_tex = '%s + (%s) = %s' % (str(M_val), str(m_val), str(kq))
        candidates = [
            M_val - m_val,
            y2 + y5,
            y1 + y4,
            y3 + y5,
            y2 + y4,
            M_val,
            m_val,
        ]

    distractors = []
    for val in candidates:
        if val != kq and val not in distractors:
            distractors.append(val)
    offset = 1
    while len(distractors) < 3:
        cand = kq + offset
        if cand != kq and cand not in distractors:
            distractors.append(cand)
        offset += 1
    random.shuffle(distractors)
    distractors = distractors[:3]

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hàm số $y=f(x)$ xác định, liên tục trên $[-%s;%s]$ và có đồ thị như hình vẽ dưới đây. '
        'Gọi $M$ và $m$ lần lượt là giá trị lớn nhất và giá trị nhỏ nhất của hàm số đã cho trên $[-%s;%s]$. '
        'Giá trị của $%s$ bằng:\n'
        '%s\n'
        % (str(a), str(a), str(a), str(a), expr_tex, hinh_ve)
    )

    # Các phương án (không có dấu chấm ở cuối, 4 phương án phân biệt)
    da_d = '\\True $%s$' % str(kq)
    da_s1 = '$%s$' % str(distractors[0])
    da_s2 = '$%s$' % str(distractors[1])
    da_s3 = '$%s$' % str(distractors[2])

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Quan sát đồ thị hàm số $y=f(x)$ trên đoạn $[-%s;%s]$, ta thấy:\\\\\n'
        '- Giá trị lớn nhất của hàm số trên đoạn $[-%s;%s]$ là $M = \\max\\limits_{[-%s;%s]} f(x) = %s$, đạt được tại $x = -%s$.\\\\\n'
        '- Giá trị nhỏ nhất của hàm số trên đoạn $[-%s;%s]$ là $m = \\min\\limits_{[-%s;%s]} f(x) = %s$, đạt được tại $x = %s$.\\\\\n'
        'Suy ra $%s = %s$.'
        % (
            str(a), str(a),
            str(a), str(a), str(a), str(a), str(M_val), str(a),
            str(a), str(a), str(a), str(a), str(m_val), str(b),
            expr_tex, calc_tex,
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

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


def bt_dang10_p2_b1_c2_ds12(self):
    # Random mốc độ tuổi bắt đầu và độ dài mỗi nhóm
    x0 = random.choice([10, 12, 15, 16, 18, 20])
    h = random.choice([5, 8, 10])
    intervals = [(x0 + i * h, x0 + (i + 1) * h) for i in range(4)]

    # Random tần số sao cho N chia hết cho 4 và Q1, Q3 nằm rõ trong các nhóm (Q1 không ở nhóm đầu)
    while True:
        n1 = random.randint(5, 10)
        n2 = random.randint(12, 20)
        n3 = random.randint(10, 18)
        n4 = random.randint(4, 10)
        freqs = [n1, n2, n3, n4]
        N = sum(freqs)
        if N % 4 != 0:
            continue

        cf = [n1, n1 + n2, n1 + n2 + n3, N]
        pos1 = N // 4
        pos3 = 3 * N // 4

        idx1 = next(i for i, v in enumerate(cf) if v >= pos1)
        idx3 = next(i for i, v in enumerate(cf) if v >= pos3)
        cf_prev1 = 0 if idx1 == 0 else cf[idx1 - 1]
        cf_prev3 = 0 if idx3 == 0 else cf[idx3 - 1]

        if idx1 >= 1 and cf_prev1 < pos1 < cf[idx1] and cf_prev3 < pos3 < cf[idx3]:
            break

    L1 = intervals[idx1][0]
    L3 = intervals[idx3][0]
    Q1 = Rational(L1, 1) + Rational(pos1 - cf_prev1, freqs[idx1]) * h
    Q3 = Rational(L3, 1) + Rational(pos3 - cf_prev3, freqs[idx3]) * h
    delta_Q = Q3 - Q1

    # Tạo phương án Đúng / Sai cho từng ý a, b, c, d với số mệnh đề đúng thuộc [1, 3]
    valid_patterns = [
        (t1, t2, t3, t4)
        for t1 in (True, False)
        for t2 in (True, False)
        for t3 in (True, False)
        for t4 in (True, False)
        if 1 <= (t1 + t2 + t3 + t4) <= 3
    ]
    is_a, is_b, is_c, is_d = random.choice(valid_patterns)

    # Ý a) Cỡ mẫu N
    N_fake = N + random.choice([-4, -2, 2, 4, 5])
    if is_a:
        stmt_a = "\\True Cỡ mẫu $N = %s$" % N
        kl_a = "đúng"
    else:
        stmt_a = "Cỡ mẫu $N = %s$" % N_fake
        kl_a = "sai"

    # Ý b) Nhóm chứa tứ phân vị thứ nhất Q1
    wrong_groups = [i for i in range(4) if i != idx1]
    idx1_fake = 0 if 0 in wrong_groups else random.choice(wrong_groups)
    a_b, b_b = intervals[idx1]
    a_bf, b_bf = intervals[idx1_fake]
    if is_b:
        stmt_b = "Nhóm chứa tứ phân vị thứ nhất $Q_1$ là nhóm $[%s; %s)$" % (a_b, b_b)
        stmt_b = "\\True " + stmt_b
        kl_b = "đúng"
    else:
        stmt_b = "Nhóm chứa tứ phân vị thứ nhất $Q_1$ là nhóm $[%s; %s)$" % (a_bf, b_bf)
        kl_b = "sai"

    # Ý c) Giá trị tứ phân vị thứ nhất Q1
    Q1_fake = Q1 + random.choice([Rational(-2, 1), Rational(-1, 1), Rational(1, 1), Rational(2, 1), Rational(1, 3), Rational(-1, 3)])
    if is_c:
        stmt_c = "\\True Tứ phân vị thứ nhất $Q_1 = %s$" % latex(Q1)
        kl_c = "đúng"
    else:
        stmt_c = "Tứ phân vị thứ nhất $Q_1 = %s$" % latex(Q1_fake)
        kl_c = "sai"

    # Ý d) Khoảng tứ phân vị Delta_Q
    delta_fake_candidates = [
        Rational(h, 1),
        delta_Q - Rational(3, 1),
        delta_Q + Rational(3, 1),
        delta_Q - Rational(4, 1),
        delta_Q + Rational(4, 1),
    ]
    delta_fake_candidates = [val for val in delta_fake_candidates if val > 0 and val != delta_Q]
    delta_fake = random.choice(delta_fake_candidates)
    if is_d:
        stmt_d = "\\True Khoảng tứ phân vị của mẫu số liệu trên là $\\Delta_Q = %s$" % latex(delta_Q)
        kl_d = "đúng"
    else:
        stmt_d = "Khoảng tứ phân vị của mẫu số liệu trên là $\\Delta_Q = %s$" % latex(delta_fake)
        kl_d = "sai"

    noidungcauhoi = (
        "Một trung tâm thể thao thống kê độ tuổi của các học viên tham gia lớp bơi lội, kết quả được cho ở bảng sau:\n"
        "\\begin{center}\n"
        "\\begin{tabular}{|c|c|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Độ tuổi} & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ \\\\\n"
        "\\hline\n"
        "\\textbf{Số học viên} & $%s$ & $%s$ & $%s$ & $%s$ \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
    ) % (
        intervals[0][0], intervals[0][1],
        intervals[1][0], intervals[1][1],
        intervals[2][0], intervals[2][1],
        intervals[3][0], intervals[3][1],
        n1, n2, n3, n4,
    )

    loigiai = (
        "a) Cỡ mẫu của mẫu số liệu là $N = %s + %s + %s + %s = %s$. Vậy mệnh đề a) %s.\\\\ \n"
        "b) Ta có $\\dfrac{N}{4} = \\dfrac{%s}{4} = %s$. Vì $%s < %s < %s$ nên nhóm chứa tứ phân vị thứ nhất $Q_1$ là nhóm $[%s; %s)$. Vậy mệnh đề b) %s.\\\\ \n"
        "c) Tứ phân vị thứ nhất của mẫu số liệu ghép nhóm là:\n"
        "$$Q_1 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s.$$"
        "Vậy mệnh đề c) %s.\\\\ \n"
        "d) Ta có $\\dfrac{3N}{4} = \\dfrac{3 \\cdot %s}{4} = %s$. Vì $%s < %s < %s$ nên nhóm chứa tứ phân vị thứ ba $Q_3$ là nhóm $[%s; %s)$.\\\\ \n"
        "Tứ phân vị thứ ba của mẫu số liệu ghép nhóm là:\n"
        "$$Q_3 = %s + \\dfrac{%s - %s}{%s} \\cdot %s = %s.$$"
        "Khoảng tứ phân vị của mẫu số liệu ghép nhóm là:\n"
        "$$\\Delta_Q = Q_3 - Q_1 = %s - %s = %s.$$"
        "Vậy mệnh đề d) %s."
    ) % (
        n1, n2, n3, n4, N, kl_a,
        N, pos1, cf_prev1, pos1, cf[idx1], intervals[idx1][0], intervals[idx1][1], kl_b,
        L1, pos1, cf_prev1, freqs[idx1], h, latex(Q1), kl_c,
        N, pos3, cf_prev3, pos3, cf[idx3], intervals[idx3][0], intervals[idx3][1],
        L3, pos3, cf_prev3, freqs[idx3], h, latex(Q3),
        latex(Q3), latex(Q1), latex(delta_Q), kl_d,
    )

    # Giữ đúng thứ tự a, b, c, d tương ứng với vị trí 1, 2, 3, 0 trong khung \choiceTFn
    list_1 = [stmt_d, stmt_a, stmt_b, stmt_c]

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choiceTFn \n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '{' + str(list_1[0]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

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


def bt_dang23_p1_b2_c2_ds12(self):
    def fmt_frac(fr):
        if fr.denominator == 1:
            return '%s' % fr.numerator
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    def fmt_paren_frac(fr):
        if fr.denominator == 1:
            return '%s^2' % fr.numerator
        return '\\left(\\dfrac{%s}{%s}\\right)^2' % (fr.numerator, fr.denominator)

    lop = random.choice(['12A1', '12A2', '12B1', '12C1', '12C2'])
    while True:
        a0 = random.choice([0, 10])
        h = random.choice([10, 20])
        f0 = randint(3, 9)
        f1 = randint(10, 22)
        f2 = randint(4, 14)
        f3 = randint(2, 8)
        n_hs = f0 + f1 + f2 + f3
        if not (28 <= n_hs <= 45):
            continue

        bounds = [a0 + i * h for i in range(5)]
        mids = [a0 + i * h + h // 2 for i in range(4)]
        freqs = [f0, f1, f2, f3]

        xbar = Fraction(sum(f * m for f, m in zip(freqs, mids)), n_hs)
        x2bar = Fraction(sum(f * (m ** 2) for f, m in zip(freqs, mids)), n_hs)
        var_frac = x2bar - xbar ** 2

        if var_frac.denominator >= 4 and var_frac.numerator + var_frac.denominator <= 3500:
            break

    a_val = var_frac.numerator
    b_val = var_frac.denominator
    ans = a_val + b_val

    pool_cand = [
        ans + 90,
        ans - 185,
        ans - 284,
        ans + 180,
        a_val - b_val if a_val - b_val > 50 else ans + 120,
        ans - 95,
        ans + 210,
    ]
    distractors = []
    for v in pool_cand:
        if v > 50 and v != ans and v not in distractors:
            distractors.append(v)
        if len(distractors) == 3:
            break

    da_d = '\\True $%s$' % ans
    da_s1 = '$%s$' % distractors[0]
    da_s2 = '$%s$' % distractors[1]
    da_s3 = '$%s$' % distractors[2]

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    noidungcauhoi = (
        'Thống kê thời gian dùng Facebook trong một ngày của $%s$ học sinh lớp $%s$, thu được kết quả như sau:\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|c|c|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Thời gian (\\textit{phút})} & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ & $[%s; %s)$ \\\\ \n'
        '\\hline\n'
        'Số học sinh & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Phương sai của mẫu số liệu ghép nhóm trên là $\\dfrac{a}{b}$, với $\\dfrac{a}{b}$ là phân số tối giản. Tính $a + b$.'
    ) % (
        n_hs, lop,
        bounds[0], bounds[1], bounds[1], bounds[2], bounds[2], bounds[3], bounds[3], bounds[4],
        f0, f1, f2, f3
    )

    loigiai = (
        'Chọn giá trị đại diện cho mỗi nhóm là trung điểm của nhóm đó, ta lần lượt được: $%s; %s; %s; %s$.\\\\ \n'
        'Số trung bình của mẫu số liệu ghép nhóm là:\\\\ \n'
        '$$\\overline{x} = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = %s.$$ \n'
        'Trung bình cộng của bình phương các giá trị đại diện là:\\\\ \n'
        '$$\\overline{x^2} = \\dfrac{%s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2}{%s} = %s.$$ \n'
        'Phương sai của mẫu số liệu ghép nhóm là:\\\\ \n'
        '$$s^2 = \\overline{x^2} - (\\overline{x})^2 = %s - %s = \\dfrac{%s}{%s}.$$ \n'
        'Suy ra $a = %s$, $b = %s$. Vậy $a + b = %s$.'
    ) % (
        mids[0], mids[1], mids[2], mids[3],
        f0, mids[0], f1, mids[1], f2, mids[2], f3, mids[3], n_hs, fmt_frac(xbar),
        f0, mids[0], f1, mids[1], f2, mids[2], f3, mids[3], n_hs, fmt_frac(x2bar),
        fmt_frac(x2bar), fmt_paren_frac(xbar), a_val, b_val,
        a_val, b_val, ans
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
        '\\choice \n'
        '{' + str(list_1[0]) + '}\n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

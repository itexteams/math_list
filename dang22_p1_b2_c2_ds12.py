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


def bt_dang22_p1_b2_c2_ds12(self):
    # Random thông số bảng phân bố tần số ghép nhóm (4 nhóm) sao cho số trung bình và phương sai đều nguyên đẹp
    while True:
        N = random.choice([20, 20, 24, 25, 30, 40])
        x0 = random.choice([6, 8, 10, 12, 14, 15, 16, 20])
        h = random.choice([2, 4, 6])

        # Sinh 4 tần số dương (tối thiểu 2) có tổng bằng N
        n1 = random.randint(2, N - 6)
        n2 = random.randint(2, N - n1 - 4)
        n3 = random.randint(2, N - n1 - n2 - 2)
        n4 = N - n1 - n2 - n3
        freqs = [n1, n2, n3, n4]

        bounds = [x0 + i * h for i in range(5)]
        mids = [x0 + h // 2 + i * h for i in range(4)]

        sum_nc = sum(freqs[i] * mids[i] for i in range(4))
        sum_nc2 = sum(freqs[i] * (mids[i] ** 2) for i in range(4))

        mean_frac = Fraction(sum_nc, N)
        sq_mean_frac = Fraction(sum_nc2, N)
        var_frac = sq_mean_frac - mean_frac ** 2

        if mean_frac.denominator == 1 and var_frac.denominator == 1:
            mean_val = int(mean_frac)
            var_val = int(var_frac)
            if var_val >= 2 and var_val != mean_val:
                break

    noidungcauhoi = (
        'Thời gian (đơn vị: phút) tự đọc sách mỗi ngày của $%s$ học sinh trong một câu lạc bộ được thống kê ở bảng sau:\n'
        '\\begin{center}\n'
        '\\renewcommand{\\arraystretch}{1.4}\n'
        '\\setlength{\\tabcolsep}{6pt}\n'
        '\\begin{tabular}{|c|c|c|c|c|}\n'
        '\\hline\n'
        '\\textbf{Thời gian (phút)} & \\makebox[1.75cm][c]{$[%s; %s)$} & \\makebox[1.75cm][c]{$[%s; %s)$} & \\makebox[1.75cm][c]{$[%s; %s)$} & \\makebox[1.75cm][c]{$[%s; %s)$} \\\\\n'
        '\\hline\n'
        '\\textbf{Số học sinh} & \\makebox[1.75cm][c]{$%s$} & \\makebox[1.75cm][c]{$%s$} & \\makebox[1.75cm][c]{$%s$} & \\makebox[1.75cm][c]{$%s$} \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}\n'
        'Phương sai của mẫu số liệu ghép nhóm trên bằng bao nhiêu?'
    ) % (
        N,
        bounds[0], bounds[1], bounds[1], bounds[2], bounds[2], bounds[3], bounds[3], bounds[4],
        freqs[0], freqs[1], freqs[2], freqs[3]
    )

    loigiai = (
        'Cỡ mẫu là $n = %s + %s + %s + %s = %s$.\\\\\n'
        'Giá trị đại diện của các nhóm $[%s; %s)$, $[%s; %s)$, $[%s; %s)$, $[%s; %s)$ lần lượt là $%s$; $%s$; $%s$; $%s$.\\\\\n'
        'Số trung bình của mẫu số liệu ghép nhóm là:\n'
        '$$\\overline{x} = \\dfrac{%s \\cdot %s + %s \\cdot %s + %s \\cdot %s + %s \\cdot %s}{%s} = \\dfrac{%s}{%s} = %s.$$\n'
        'Phương sai của mẫu số liệu ghép nhóm là:\n'
        '$$s^2 = \\dfrac{%s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2 + %s \\cdot %s^2}{%s} - %s^2 = \\dfrac{%s}{%s} - %s = %s - %s = %s.$$'
    ) % (
        freqs[0], freqs[1], freqs[2], freqs[3], N,
        bounds[0], bounds[1], bounds[1], bounds[2], bounds[2], bounds[3], bounds[3], bounds[4],
        mids[0], mids[1], mids[2], mids[3],
        freqs[0], mids[0], freqs[1], mids[1], freqs[2], mids[2], freqs[3], mids[3], N, sum_nc, N, mean_val,
        freqs[0], mids[0], freqs[1], mids[1], freqs[2], mids[2], freqs[3], mids[3], N, mean_val,
        sum_nc2, N, mean_val ** 2, int(sq_mean_frac), mean_val ** 2, var_val
    )

    # Tạo 3 phương án nhiễu hợp lý, đôi một khác nhau và khác đáp án đúng
    wrong_vals = []
    if mean_val > 0 and mean_val != var_val:
        wrong_vals.append(mean_val)

    candidates = [var_val + 2, var_val + 4, var_val - 2, var_val + 6, var_val - 4, var_val + 8]
    for cand in candidates:
        if cand > 0 and cand != var_val and cand not in wrong_vals:
            wrong_vals.append(cand)
        if len(wrong_vals) == 3:
            break

    # Sắp xếp và xáo trộn 4 phương án trả lời (không thêm dấu chấm cuối câu)
    list_1 = [
        '\\True $%s$' % var_val,
        '$%s$' % wrong_vals[0],
        '$%s$' % wrong_vals[1],
        '$%s$' % wrong_vals[2],
    ]
    random.shuffle(list_1)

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

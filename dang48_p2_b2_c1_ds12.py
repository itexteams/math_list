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


def bt_dang48_p2_b2_c1_ds12(self):
    # Random kích thước cạnh đáy tối ưu chẵn x0 để thể tích V = x0^3 / 2 là số nguyên dương
    x0 = random.choice([2, 2, 4, 6, 8, 10])
    V = (x0 ** 3) // 2
    two_V = 2 * V
    four_V = 4 * V

    # Chọn tổ hợp Đúng/Sai sao cho 1 <= count_true <= 3
    valid_patterns = [
        (t1, t2, t3, t4)
        for t1 in (True, False)
        for t2 in (True, False)
        for t3 in (True, False)
        for t4 in (True, False)
        if 1 <= (t1 + t2 + t3 + t4) <= 3
    ]
    is_a, is_b, is_c, is_d = random.choice(valid_patterns)

    # Ý a) Chiều cao h theo x
    if is_a:
        stmt_a = "\\True Chiều cao $h$ của thùng tính theo cạnh đáy $x$ là $h = \\dfrac{%s}{x^2}\\text{ (m)}$" % V
        kl_a = "đúng"
    else:
        stmt_a = random.choice([
            "Chiều cao $h$ của thùng tính theo cạnh đáy $x$ là $h = \\dfrac{%s}{x}\\text{ (m)}$" % V,
            "Chiều cao $h$ của thùng tính theo cạnh đáy $x$ là $h = \\dfrac{%s}{x^2}\\text{ (m)}$" % four_V,
        ])
        kl_a = "sai"

    # Ý b) Diện tích xung quanh S_xq
    if is_b:
        stmt_b = "\\True Diện tích xung quanh của thùng là $S_{xq} = 4hx\\text{ (m}^2)$"
        kl_b = "đúng"
    else:
        stmt_b = random.choice([
            "Diện tích xung quanh của thùng là $S_{xq} = hx\\text{ (m}^2)$",
            "Diện tích xung quanh của thùng là $S_{xq} = 2hx\\text{ (m}^2)$",
        ])
        kl_b = "sai"

    # Ý c) Diện tích tôn cần dùng S(x)
    if is_c:
        stmt_c = "\\True Diện tích tôn cần dùng để làm thùng là $S(x) = x^2 + \\dfrac{%s}{x}\\text{ (m}^2)$" % four_V
        kl_c = "đúng"
    else:
        stmt_c = random.choice([
            "Diện tích tôn cần dùng để làm thùng là $S(x) = 2x^2 + \\dfrac{%s}{x}\\text{ (m}^2)$" % four_V,
            "Diện tích tôn cần dùng để làm thùng là $S(x) = x^2 + \\dfrac{%s}{x}\\text{ (m}^2)$" % V,
        ])
        kl_c = "sai"

    # Ý d) Giá trị x để diện tích tôn nhỏ nhất
    x_fake = random.choice([x0 // 2, x0 + 1, x0 + 2])
    if is_d:
        stmt_d = "\\True Để diện tích tôn cần dùng là nhỏ nhất, thợ cơ khí cần chọn cạnh đáy có kích thước $x = %s\\text{ (m)}$" % x0
        kl_d = "đúng"
    else:
        stmt_d = "Để diện tích tôn cần dùng là nhỏ nhất, thợ cơ khí cần chọn cạnh đáy có kích thước $x = %s\\text{ (m)}$" % x_fake
        kl_d = "sai"

    # Hình vẽ TikZ cố định tọa độ, nét đen dày 1pt, nét khuất dashed
    tikz_hinh = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (-1.0,-0.75);\n"
        "\\coordinate (C) at (2.2,-0.75);\n"
        "\\coordinate (D) at (3.2,0);\n"
        "\\coordinate (Ap) at (0,2.0);\n"
        "\\coordinate (Bp) at (-1.0,1.25);\n"
        "\\coordinate (Cp) at (2.2,1.25);\n"
        "\\coordinate (Dp) at (3.2,2.0);\n"
        "\\draw[line width=1pt, dashed] (A)--(B);\n"
        "\\draw[line width=1pt, dashed] (A)--(D);\n"
        "\\draw[line width=1pt, dashed] (A)--(Ap);\n"
        "\\draw[line width=1pt] (B)--(C) node[midway, below=3pt] {$x\\text{ (m)}$};\n"
        "\\draw[line width=1pt] (C)--(D) node[midway, below right] {$x\\text{ (m)}$};\n"
        "\\draw[line width=1pt] (D)--(Dp) node[midway, right=3pt] {$h\\text{ (m)}$};\n"
        "\\draw[line width=1pt] (B)--(Bp)--(Cp)--(Dp)--(Ap)--(Bp);\n"
        "\\draw[line width=1pt] (C)--(Cp);\n"
        "\\draw[line width=1pt] (Ap)--(Dp);\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    )

    noidungcauhoi = (
        "Một người thợ cơ khí nhận làm một cái thùng bằng tôn dạng hình hộp chữ nhật không có nắp. "
        "Thùng có đáy là hình vuông cạnh $x\\text{ (m)}$, chiều cao là $h\\text{ (m)}$, thể tích là $%s\\text{ m}^3$ "
        "và bỏ qua phần tôn dùng để gấp mép, ghép nối (tham khảo hình vẽ kèm theo).\n"
        "%s"
    ) % (V, tikz_hinh)

    loigiai = (
        "a) Vì thể tích thùng là $%s\\text{ m}^3$ và đáy là hình vuông cạnh $x$ nên $x^2 h = %s \\Rightarrow h = \\dfrac{%s}{x^2}\\text{ (m)}$ ($x > 0$). "
        "Vậy mệnh đề a) %s.\\\\ \n"
        "b) Thùng có bốn mặt bên đều là hình chữ nhật kích thước $x$ và $h$ nên diện tích xung quanh của thùng là $S_{xq} = 4hx\\text{ (m}^2)$. "
        "Vậy mệnh đề b) %s.\\\\ \n"
        "c) Vì thùng không có nắp nên diện tích tôn cần dùng gồm diện tích một mặt đáy và diện tích xung quanh:\\\\ \n"
        "$S(x) = x^2 + 4hx = x^2 + 4x \\cdot \\dfrac{%s}{x^2} = x^2 + \\dfrac{%s}{x}\\text{ (m}^2)$ ($x > 0$). "
        "Vậy mệnh đề c) %s.\\\\ \n"
        "d) Xét hàm số $S(x) = x^2 + \\dfrac{%s}{x}$ trên khoảng $(0; +\\infty)$, ta có:\\\\ \n"
        "$S'(x) = 2x - \\dfrac{%s}{x^2} = \\dfrac{2(x^3 - %s)}{x^2}$.\\\\ \n"
        "$S'(x) = 0 \\Leftrightarrow x^3 = %s \\Leftrightarrow x = %s$.\\\\ \n"
        "Trên khoảng $(0; %s)$ ta có $S'(x) < 0$, trên khoảng $(%s; +\\infty)$ ta có $S'(x) > 0$.\\\\ \n"
        "Do đó $S(x)$ đạt giá trị nhỏ nhất trên $(0; +\\infty)$ tại $x = %s\\text{ (m)}$. Vậy mệnh đề d) %s."
    ) % (
        V, V, V, kl_a,
        kl_b,
        V, four_V, kl_c,
        four_V,
        four_V, two_V,
        two_V, x0,
        x0, x0,
        x0, kl_d,
    )

    # Giữ thứ tự a, b, c, d khớp 1, 2, 3, 0 trong \choiceTFn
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

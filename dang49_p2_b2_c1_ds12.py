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


def bt_dang49_p2_b2_c1_ds12(self):
    # Random hàm y = (ax + b)/(x + d) với ad - b != 0, d != 0 và đoạn [m; n] không chứa x_pole = -d
    while True:
        a = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
        b = random.choice([-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6])
        d = random.choice([-4, -3, -2, -1, 1, 1, 2, 3, 4])
        delta = a * d - b
        if delta == 0:
            continue
        x_pole = -d
        m = random.choice([-2, -1, 0, 0, 1, 2])
        n = m + random.choice([1, 1, 2, 3])
        if not (m <= x_pole <= n):
            break

    num_tex = latex(a * x + b)
    den_tex = latex(x + d)
    fn_tex = "\\dfrac{%s}{%s}" % (num_tex, den_tex)

    x_pt = 0 if (m == 0 or n == 0) else m
    val_pt = Rational(a * x_pt + b, x_pt + d)
    val_m = Rational(a * m + b, m + d)
    val_n = Rational(a * n + b, n + d)

    if delta > 0:
        sign_cmp = ">"
        mono_text = "đồng biến"
        max_val, min_val = val_n, val_m
        x_max, x_min = n, m
    else:
        sign_cmp = "<"
        mono_text = "nghịch biến"
        max_val, min_val = val_m, val_n
        x_max, x_min = m, n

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

    # Ý a) Tập xác định
    if is_a:
        stmt_a = "\\True Tập xác định của hàm số đã cho là $D = \\mathbb{R} \\setminus \\left\\{%s\\right\\}$" % x_pole
        kl_a = "đúng"
    else:
        stmt_a = "Tập xác định của hàm số đã cho là $D = \\mathbb{R} \\setminus \\left\\{%s\\right\\}$" % (-x_pole)
        kl_a = "sai"

    # Ý b) Tính f(x_pt)
    val_pt_fake = -val_pt if val_pt != 0 else val_pt + 2
    if is_b:
        stmt_b = "\\True $f(%s) = %s$" % (x_pt, latex(val_pt))
        kl_b = "đúng"
    else:
        stmt_b = "$f(%s) = %s$" % (x_pt, latex(val_pt_fake))
        kl_b = "sai"

    # Ý c) Đạo hàm y'
    delta_fake = random.choice([-delta, delta + 2 if delta + 2 != 0 else delta - 2])
    if is_c:
        stmt_c = "\\True Đạo hàm của hàm số là $y' = \\dfrac{%s}{(%s)^2}$" % (delta, den_tex)
        kl_c = "đúng"
    else:
        stmt_c = "Đạo hàm của hàm số là $y' = \\dfrac{%s}{(%s)^2}$" % (delta_fake, den_tex)
        kl_c = "sai"

    # Ý d) GTLN hoặc GTNN trên đoạn [m; n]
    ask_max = random.choice([True, True, False])
    if ask_max:
        ext_label = "Giá trị lớn nhất"
        true_ext, fake_ext = max_val, min_val
        kl_ext_tex = "\\max\\limits_{[%s; %s]} f(x) = f(%s) = %s" % (m, n, x_max, latex(max_val))
    else:
        ext_label = "Giá trị nhỏ nhất"
        true_ext, fake_ext = min_val, max_val
        kl_ext_tex = "\\min\\limits_{[%s; %s]} f(x) = f(%s) = %s" % (m, n, x_min, latex(min_val))

    if is_d:
        stmt_d = "\\True %s của hàm số trên đoạn $[%s; %s]$ bằng $%s$" % (ext_label, m, n, latex(true_ext))
        kl_d = "đúng"
    else:
        stmt_d = "%s của hàm số trên đoạn $[%s; %s]$ bằng $%s$" % (ext_label, m, n, latex(fake_ext))
        kl_d = "sai"

    noidungcauhoi = "Cho hàm số $y = f(x) = %s$ có đồ thị $(C)$.\n" % fn_tex

    b_calc_tex = "(%s)" % b if b < 0 else str(b)
    d_mul_tex = "(%s)" % d if d < 0 else str(d)

    loigiai = (
        "a) Điều kiện xác định: $%s \\neq 0 \\Leftrightarrow x \\neq %s$.\\\\ \n"
        "Vậy tập xác định của hàm số là $D = \\mathbb{R} \\setminus \\left\\{%s\\right\\}$. Mệnh đề a) %s.\\\\ \n"
        "b) Ta có $f(%s) = \\dfrac{%s \\cdot %s + (%s)}{%s + (%s)} = %s$. Vậy mệnh đề b) %s.\\\\ \n"
        "c) Với mọi $x \\neq %s$, ta có $y' = \\dfrac{%s \\cdot %s - 1 \\cdot %s}{(%s)^2} = \\dfrac{%s}{(%s)^2}$. Vậy mệnh đề c) %s.\\\\ \n"
        "d) Trên đoạn $[%s; %s]$, hàm số liên tục và có $y' = \\dfrac{%s}{(%s)^2} %s 0$ nên hàm số %s trên đoạn $[%s; %s]$.\\\\ \n"
        "Ta có $f(%s) = %s$ và $f(%s) = %s$, suy ra $%s$. Vậy mệnh đề d) %s."
    ) % (
        den_tex, x_pole,
        x_pole, kl_a,
        x_pt, a, x_pt if x_pt >= 0 else "(%s)" % x_pt, b, x_pt, d, latex(val_pt), kl_b,
        x_pole, a, d_mul_tex, b_calc_tex, den_tex, delta, den_tex, kl_c,
        m, n, delta, den_tex, sign_cmp, mono_text, m, n,
        m, latex(val_m), n, latex(val_n), kl_ext_tex, kl_d,
    )

    # Giữ thứ tự a, b, c, d khớp 1, 2, 3, 0 trong khung \choiceTFn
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

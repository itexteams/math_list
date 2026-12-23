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


def bt_dang82_p2_b3_c1_hh12(self):
    nonzero_a = [-4, -3, -2, -1, 1, 2, 3, 4]
    nonzero_u = [-3, -2, -1, 1, 2, 3]

    # Random tam giác ABC sao cho A, B cùng tính chẵn lẻ (trung điểm I nguyên) và A, B, C không thẳng hàng
    while True:
        xA = random.choice(nonzero_a)
        yA = random.choice(nonzero_a)
        zA = random.choice(nonzero_a)

        ux = random.choice(nonzero_u)
        uy = random.choice(nonzero_u)
        uz = random.choice(nonzero_u)
        abx, aby, abz = 2 * ux, 2 * uy, 2 * uz
        xB, yB, zB = xA + abx, yA + aby, zA + abz

        xC = random.randint(-5, 5)
        yC = random.randint(-5, 5)
        zC = random.randint(-5, 5)
        acx, acy, acz = xC - xA, yC - yA, zC - zA

        cross_x = aby * acz - abz * acy
        cross_y = abz * acx - abx * acz
        cross_z = abx * acy - aby * acx
        if (cross_x, cross_y, cross_z) != (0, 0, 0):
            break

    xI, yI, zI = xA + ux, yA + uy, zA + uz
    dot_val = abx * acx + aby * acy + abz * acz

    def fmt_ijk(c1, c2, c3):
        parts = []
        for idx, (coef, vec_name) in enumerate([(c1, "\\vec{i}"), (c2, "\\vec{j}"), (c3, "\\vec{k}")]):
            if idx == 0:
                if coef == 1:
                    parts.append(vec_name)
                elif coef == -1:
                    parts.append("-" + vec_name)
                else:
                    parts.append("%s%s" % (coef, vec_name))
            else:
                if coef == 1:
                    parts.append("+ %s" % vec_name)
                elif coef == -1:
                    parts.append("- %s" % vec_name)
                elif coef > 0:
                    parts.append("+ %s%s" % (coef, vec_name))
                else:
                    parts.append("- %s%s" % (-coef, vec_name))
        return " ".join(parts)

    def fmt_sub(b_val, a_val):
        return "%s - (%s)" % (b_val, a_val) if a_val < 0 else "%s - %s" % (b_val, a_val)

    def fmt_add(a_val, b_val):
        return "%s + (%s)" % (a_val, b_val) if b_val < 0 else "%s + %s" % (a_val, b_val)

    def fmt_mul(u_val, v_val):
        u_s = "(%s)" % u_val if u_val < 0 else str(u_val)
        v_s = "(%s)" % v_val if v_val < 0 else str(v_val)
        return "%s \\cdot %s" % (u_s, v_s)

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

    # Ý a) Biểu diễn vec(OA) theo i, j, k
    oa_true_tex = fmt_ijk(xA, yA, zA)
    oa_fake_tex = fmt_ijk(-xA, yA, -zA)
    if is_a:
        stmt_a = "\\True $\\overrightarrow{OA} = %s$" % oa_true_tex
        kl_a = "đúng"
    else:
        stmt_a = "$\\overrightarrow{OA} = %s$" % oa_fake_tex
        kl_a = "sai"

    # Ý b) Tọa độ vec(AB)
    ab_fake = (-abx, aby, abz)
    if is_b:
        stmt_b = "\\True $\\overrightarrow{AB} = (%s; %s; %s)$" % (abx, aby, abz)
        kl_b = "đúng"
    else:
        stmt_b = "$\\overrightarrow{AB} = (%s; %s; %s)$" % ab_fake
        kl_b = "sai"

    # Ý c) Tọa độ trung điểm I của AB (nhiễu là (B - A)/2 như ảnh gốc)
    if is_c:
        stmt_c = "\\True $I(%s; %s; %s)$" % (xI, yI, zI)
        kl_c = "đúng"
    else:
        stmt_c = "$I(%s; %s; %s)$" % (ux, uy, uz)
        kl_c = "sai"

    # Ý d) Tích vô hướng vec(AB) . vec(AC)
    dot_fake = dot_val + random.choice([-4, -2, 2, 4])
    if is_d:
        stmt_d = "\\True $\\overrightarrow{AB} \\cdot \\overrightarrow{AC} = %s$" % dot_val
        kl_d = "đúng"
    else:
        stmt_d = "$\\overrightarrow{AB} \\cdot \\overrightarrow{AC} = %s$" % dot_fake
        kl_d = "sai"

    noidungcauhoi = (
        "Trong không gian $Oxyz$, cho tam giác $ABC$ có "
        "$A(%s; %s; %s)$, $B(%s; %s; %s)$, $C(%s; %s; %s)$ "
        "và $I$ là trung điểm của đoạn thẳng $AB$.\n"
    ) % (xA, yA, zA, xB, yB, zB, xC, yC, zC)

    loigiai = (
        "a) Vì $A(%s; %s; %s)$ nên $\\overrightarrow{OA} = (%s; %s; %s) = %s$. Vậy mệnh đề a) %s.\\\\ \n"
        "b) Ta có $\\overrightarrow{AB} = (%s; %s; %s) = (%s; %s; %s)$. Vậy mệnh đề b) %s.\\\\ \n"
        "c) Tọa độ trung điểm $I$ của đoạn thẳng $AB$ là:\n"
        "$I\\left(\\dfrac{%s}{2}; \\dfrac{%s}{2}; \\dfrac{%s}{2}\\right) = (%s; %s; %s)$. Vậy mệnh đề c) %s.\\\\ \n"
        "d) Ta có $\\overrightarrow{AC} = (%s; %s; %s) = (%s; %s; %s)$.\\\\ \n"
        "Do đó $\\overrightarrow{AB} \\cdot \\overrightarrow{AC} = %s + %s + %s = %s$. Vậy mệnh đề d) %s."
    ) % (
        xA, yA, zA, xA, yA, zA, oa_true_tex, kl_a,
        fmt_sub(xB, xA), fmt_sub(yB, yA), fmt_sub(zB, zA), abx, aby, abz, kl_b,
        fmt_add(xA, xB), fmt_add(yA, yB), fmt_add(zA, zB), xI, yI, zI, kl_c,
        fmt_sub(xC, xA), fmt_sub(yC, yA), fmt_sub(zC, zA), acx, acy, acz,
        fmt_mul(abx, acx), fmt_mul(aby, acy), fmt_mul(abz, acz), dot_val, kl_d,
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

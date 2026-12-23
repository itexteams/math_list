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


def bt_dang30_p3_b3_c1_hh12(self):
    def fmt_poly_t(a_coef, b_coef, c_coef):
        terms = ['%st^2' % ('' if a_coef == 1 else a_coef)]
        if b_coef > 0:
            terms.append(' + %st' % ('' if b_coef == 1 else b_coef))
        elif b_coef < 0:
            terms.append(' - %st' % ('' if b_coef == -1 else -b_coef))
        if c_coef > 0:
            terms.append(' + %s' % c_coef)
        elif c_coef < 0:
            terms.append(' - %s' % (-c_coef))
        return ''.join(terms)

    def fmt_lin_t(p_val, u_val):
        if u_val == 0:
            return '%s' % p_val
        if u_val > 0:
            u_str = 't' if u_val == 1 else '%st' % u_val
            return '%s + %s' % (p_val, u_str)
        u_str = 't' if u_val == -1 else '%st' % (-u_val)
        return '%s - %s' % (p_val, u_str)

    # Tìm bộ vectơ trực giao r0 vuông góc u = v2 - v1 sao cho |r0| nguyên đẹp và t0 nằm gọn trong [0; T]
    while True:
        # Chọn u là vectơ vận tốc tương đối v2 - v1 có độ dài nguyên nhỏ (chuẩn 3 hoặc 5 hoặc 7)
        u_pool = [
            (-2, 2, -1), (-2, 1, -2), (-1, 2, -2),
            (2, -2, -1), (1, 2, -2), (2, 1, -2),
            (-3, 4, 0), (-4, 3, 0), (0, 3, -4), (2, 3, -6)
        ]
        u = random.choice(u_pool)
        u2 = u[0] ** 2 + u[1] ** 2 + u[2] ** 2

        # Chọn r0 nguyên có độ dài nguyên (từ 3 đến 21) và r0.u = 0
        r_candidates = []
        for rx in range(-12, 13):
            for ry in range(-12, 13):
                for rz in range(-12, 13):
                    if (rx, ry, rz) == (0, 0, 0):
                        continue
                    if rx * u[0] + ry * u[1] + rz * u[2] != 0:
                        continue
                    s = rx * rx + ry * ry + rz * rz
                    d = math.isqrt(s)
                    if d * d == s and 3 <= d <= 21:
                        r_candidates.append(((rx, ry, rz), d))
        if not r_candidates:
            continue

        r0, d_min = random.choice(r_candidates)

        # Chọn v1 dương hoặc vừa phải và suy ra v2 = v1 + u
        v1x = random.randint(2, 5)
        v1y = random.randint(1, 5)
        v1z = random.randint(2, 4)
        v2x = v1x + u[0]
        v2y = v1y + u[1]
        v2z = v1z + u[2]
        if v2x < 1 or v2y < 1 or v2z < 0:
            continue

        T_total = random.choice([12, 15, 15, 18, 20])
        t0 = random.randint(3, min(10, T_total - 2))

        # Tại t = t0: M1M2 = r0 => AB + t0 * u = r0 => AB = r0 - t0 * u
        px = r0[0] - t0 * u[0]
        py = r0[1] - t0 * u[1]
        pz = r0[2] - t0 * u[2]

        xA = random.randint(1, 8)
        yA = random.randint(2, 12)
        zA = random.randint(10, 20)

        xB = xA + px
        yB = yA + py
        zB = zA + pz

        if not (1 <= xB <= 30 and 1 <= yB <= 30 and zB >= zA + 4 and zB <= 40):
            continue
        break

    # Hệ số tam thức M1M2^2 = a_q t^2 + b_q t + c_q
    a_q = u2
    b_q = 2 * (px * u[0] + py * u[1] + pz * u[2])
    c_q = px * px + py * py + pz * pz
    d_min_sq = d_min * d_min

    poly_f_tex = fmt_poly_t(a_q, b_q, c_q)
    mx_tex = fmt_lin_t(px, u[0])
    my_tex = fmt_lin_t(py, u[1])
    mz_tex = fmt_lin_t(pz, u[2])

    # Hình vẽ TikZ cố định phối cảnh, đồng bộ tọa độ điểm A và B theo số liệu đề bài
    hinh_ve = (
        '\\begin{center}\n'
        '\\scalebox{0.62}{\n'
        '\\begin{tikzpicture}[x=1cm,y=1cm,line cap=round,line join=round,>=stealth]\n'
        '\\definecolor{skyDeep}{RGB}{32,108,186}\n'
        '\\definecolor{skyMid}{RGB}{88,162,222}\n'
        '\\definecolor{skyHorizon}{RGB}{182,224,244}\n'
        '\\definecolor{cloudWhite}{RGB}{248,252,255}\n'
        '\\definecolor{cloudShade}{RGB}{188,214,234}\n'
        '\\definecolor{mountFar}{RGB}{92,138,142}\n'
        '\\definecolor{mountNear}{RGB}{72,126,112}\n'
        '\\definecolor{grassLight}{RGB}{162,208,98}\n'
        '\\definecolor{grassMid}{RGB}{118,172,78}\n'
        '\\definecolor{grassDark}{RGB}{66,112,52}\n'
        '\\definecolor{lineGlow}{RGB}{125,228,245}\n'
        '\\definecolor{lineCore}{RGB}{242,253,255}\n'
        '\\definecolor{textOutline}{RGB}{36,68,92}\n'
        '\\definecolor{droneGray}{RGB}{78,86,96}\n'
        '\\definecolor{droneDark}{RGB}{44,50,58}\n'
        '\\definecolor{droneOrange}{RGB}{236,128,48}\n'
        '\\definecolor{droneBlue}{RGB}{52,148,218}\n'
        '\\definecolor{droneWhite}{RGB}{242,246,250}\n'
        '\\definecolor{droneShade}{RGB}{192,206,218}\n'
        '\\path[use as bounding box] (0,0) rectangle (14.0,10.0);\n'
        '\\shade[top color=skyDeep, bottom color=skyHorizon] (0,2.6) rectangle (14.0,10.0);\n'
        '\\shade[top color=skyDeep, bottom color=skyMid, opacity=0.6] (0,5.5) rectangle (14.0,10.0);\n'
        '\\foreach \\ang/\\w in {215/0.8, 222/0.5, 230/0.9} {\n'
        '\\fill[white, opacity=0.07] (13.8,9.8) -- ++(\\ang:11) -- ++(\\ang+8:0.8) -- cycle;\n'
        '}\n'
        '\\begin{scope}[shift={(1.8,4.6)}]\n'
        '\\fill[cloudShade, opacity=0.85] (0,-0.4) ellipse [x radius=2.0, y radius=0.9];\n'
        '\\fill[cloudWhite] (-0.8,0.2) ellipse [x radius=1.2, y radius=1.1];\n'
        '\\fill[cloudWhite] (0.5,0.6) ellipse [x radius=1.4, y radius=1.3];\n'
        '\\fill[cloudWhite] (-0.2,1.6) ellipse [x radius=1.0, y radius=0.95];\n'
        '\\fill[cloudWhite] (1.3,0.0) ellipse [x radius=1.1, y radius=0.85];\n'
        '\\fill[cloudShade, opacity=0.45] (-0.6,-0.2) ellipse [x radius=1.0, y radius=0.45];\n'
        '\\fill[cloudShade, opacity=0.35] (0.9,-0.25) ellipse [x radius=0.85, y radius=0.35];\n'
        '\\end{scope}\n'
        '\\foreach \\cx/\\cy/\\rx/\\ry in {11.5/8.6/1.8/0.55, 12.6/9.1/1.2/0.45, 9.2/7.9/1.1/0.28,\n'
        '5.2/7.6/0.9/0.22, 1.0/7.8/1.1/0.35, 7.6/5.2/1.4/0.30} {\n'
        '\\fill[cloudWhite, opacity=0.72] (\\cx,\\cy) ellipse [x radius=\\rx, y radius=\\ry];\n'
        '\\fill[cloudShade, opacity=0.25] (\\cx,\\cy-\\ry*0.35) ellipse [x radius=\\rx*0.85, y radius=\\ry*0.45];\n'
        '}\n'
        '\\fill[mountFar]\n'
        '(0,2.7) -- (0,3.8) .. controls (1.4,4.2) and (2.6,3.5) .. (3.8,3.9)\n'
        '.. controls (5.0,4.2) and (6.2,3.4) .. (7.5,3.7)\n'
        '.. controls (8.8,4.0) and (10.2,3.5) .. (11.5,3.8)\n'
        '.. controls (12.6,4.1) and (13.3,3.6) .. (14.0,3.9)\n'
        '-- (14.0,2.7) -- cycle;\n'
        '\\fill[mountNear]\n'
        '(0,2.5) .. controls (1.8,3.2) and (3.2,2.7) .. (5.0,3.1)\n'
        '.. controls (6.8,3.4) and (8.6,2.8) .. (10.5,3.2)\n'
        '.. controls (12.2,3.5) and (13.2,3.0) .. (14.0,3.3)\n'
        '-- (14.0,2.4) -- (0,2.4) -- cycle;\n'
        '\\shade[top color=grassLight, bottom color=grassMid] (0,0.9) rectangle (14.0,2.75);\n'
        '\\shade[top color=grassMid, bottom color=grassDark] (0,0) rectangle (14.0,1.35);\n'
        '\\foreach \\bx/\\by/\\br in {0.4/3.1/0.45, 0.9/3.2/0.38, 12.7/3.1/0.42, 13.5/3.2/0.48} {\n'
        '\\fill[grassDark] (\\bx,\\by) circle (\\br);\n'
        '\\fill[grassMid] (\\bx-0.08,\\by+0.12) circle ({\\br*0.7});\n'
        '}\n'
        '\\foreach \\x in {0.1,0.35,...,13.9}{\n'
        '\\draw[grassDark!90!black, line width=0.55pt] (\\x,0.0) -- ++(0.06,0.48);\n'
        '\\draw[grassDark, line width=0.45pt] (\\x+0.12,0.0) -- ++(-0.07,0.38);\n'
        '}\n'
        '\\coordinate (O) at (3.25,2.75);\n'
        '\\foreach \\i in {0,1,2,3,4} {\n'
        '\\draw[lineCore, opacity=0.78, line width=0.95pt]\n'
        '($(O) + ({-\\i*0.58},{-\\i*0.33})$) -- ++(8.2,0);\n'
        '}\n'
        '\\foreach \\j in {0,1,2,3,4,5,6} {\n'
        '\\draw[lineCore, opacity=0.78, line width=0.95pt]\n'
        '($(O) + ({\\j*1.366},0)$) -- ++(-2.32,-1.32);\n'
        '}\n'
        '\\foreach \\lw/\\col in {4.4/lineGlow, 2.0/lineCore} {\n'
        '\\draw[->, line width=\\lw pt, draw=\\col] (O) -- ++(0,6.2);\n'
        '\\draw[->, line width=\\lw pt, draw=\\col] (O) -- ++(10.0,0);\n'
        '\\draw[->, line width=\\lw pt, draw=\\col] (O) -- ++(-3.0,-1.72);\n'
        '}\n'
        '\\fill[white] (O) circle (0.14);\n'
        '\\node[font=\\itshape\\bfseries\\LARGE, text=white, fill=textOutline, fill opacity=0.45, text opacity=1, inner sep=1.5pt, rounded corners=2pt] at ($(O)+(0.45,5.95)$) {z};\n'
        '\\node[font=\\itshape\\bfseries\\LARGE, text=white, fill=textOutline, fill opacity=0.45, text opacity=1, inner sep=1.5pt, rounded corners=2pt] at ($(O)+(9.75,-0.55)$) {y};\n'
        '\\node[font=\\itshape\\bfseries\\LARGE, text=white, fill=textOutline, fill opacity=0.45, text opacity=1, inner sep=1.5pt, rounded corners=2pt] at ($(O)+(-2.65,-2.05)$) {x};\n'
        '\\node[font=\\itshape\\bfseries\\LARGE, text=white, fill=textOutline, fill opacity=0.45, text opacity=1, inner sep=1.5pt, rounded corners=2pt] at ($(O)+(-0.48,0.22)$) {O};\n'
        '\\coordinate (A) at (5.15,3.70);\n'
        '\\coordinate (B) at (4.85,7.45);\n'
        '\\coordinate (M1) at (9.55,5.00);\n'
        '\\coordinate (M2) at (8.95,7.15);\n'
        '\\draw[white, line width=1.4pt, densely dotted] (A) -- (5.15,2.20);\n'
        '\\draw[white, line width=1.4pt, densely dotted] (B) -- (4.85,2.45);\n'
        '\\draw[->, line width=3.2pt, draw=lineGlow] (A) -- (12.85,5.88);\n'
        '\\draw[->, line width=1.6pt, draw=lineCore] (A) -- (12.85,5.88);\n'
        '\\draw[->, line width=3.2pt, draw=lineGlow] (B) -- (12.85,6.85);\n'
        '\\draw[->, line width=1.6pt, draw=lineCore] (B) -- (12.85,6.85);\n'
        '\\draw[lineGlow, line width=3.0pt, dashed] (M2) -- (M1);\n'
        '\\draw[lineCore, line width=1.4pt, dashed] (M2) -- (M1);\n'
        '\\fill[white] (A) circle (0.13);\n'
        '\\fill[white] (B) circle (0.13);\n'
        '\\node[font=\\bfseries\\Large, text=white, fill=textOutline, fill opacity=0.55, text opacity=1, inner sep=2pt, rounded corners=2pt, anchor=west] at (5.35,3.25) {$A(%s; %s; %s)$};\n'
        '\\node[font=\\bfseries\\Large, text=white, fill=textOutline, fill opacity=0.55, text opacity=1, inner sep=2pt, rounded corners=2pt, anchor=west] at (5.05,6.75) {$B(%s; %s; %s)$};\n'
        '\\node[font=\\bfseries\\LARGE, text=white, fill=textOutline, fill opacity=0.55, text opacity=1, inner sep=2pt, rounded corners=2pt] at (13.30,5.88) {$\\overline{v}_{1}$};\n'
        '\\node[font=\\bfseries\\LARGE, text=white, fill=textOutline, fill opacity=0.55, text opacity=1, inner sep=2pt, rounded corners=2pt] at (13.30,6.85) {$\\overline{v}_{2}$};\n'
        '\\begin{scope}[shift={(M1)}, scale=1.05]\n'
        '\\draw[droneShade, line width=3.2pt] (-0.38,0.12) -- (-0.98,0.38);\n'
        '\\draw[droneShade, line width=3.2pt] (0.38,0.12) -- (0.98,0.38);\n'
        '\\draw[droneWhite, line width=3.2pt] (-0.35,-0.08) -- (-0.88,-0.28);\n'
        '\\draw[droneWhite, line width=3.2pt] (0.35,-0.08) -- (0.88,-0.28);\n'
        '\\draw[droneBlue, line width=1.8pt] (0.52,-0.15) -- (0.72,-0.22);\n'
        '\\draw[droneShade, line width=2.0pt] (-0.38,-0.18) -- (-0.48,-0.68) -- (-0.12,-0.52);\n'
        '\\draw[droneWhite, line width=2.0pt] (0.38,-0.18) -- (0.48,-0.68) -- (0.12,-0.52);\n'
        '\\fill[green!85!black] (-0.88,-0.32) circle (0.045);\n'
        '\\fill[red!85!black] (0.88,-0.32) circle (0.045);\n'
        '\\foreach \\rx/\\ry in {-0.98/0.44, 0.98/0.44, -0.88/-0.22, 0.88/-0.22} {\n'
        '\\fill[white, opacity=0.45] (\\rx,\\ry) ellipse [x radius=0.48, y radius=0.11];\n'
        '\\draw[droneDark!60, line width=0.6pt] (\\rx,\\ry) ellipse [x radius=0.48, y radius=0.11];\n'
        '\\fill[droneDark] (\\rx,\\ry) circle (0.06);\n'
        '}\n'
        '\\fill[droneDark] (-0.16,-0.30) rectangle (0.16,-0.56);\n'
        '\\fill[droneGray] (0.0,-0.45) circle (0.12);\n'
        '\\fill[black] (0.04,-0.45) circle (0.07);\n'
        '\\fill[lineCore] (0.06,-0.43) circle (0.02);\n'
        '\\fill[droneWhite]\n'
        '(-0.56,0.08) -- (-0.28,0.28) -- (0.28,0.28) -- (0.56,0.08)\n'
        '-- (0.42,-0.22) -- (-0.42,-0.22) -- cycle;\n'
        '\\draw[droneDark!80, line width=0.9pt]\n'
        '(-0.56,0.08) -- (-0.28,0.28) -- (0.28,0.28) -- (0.56,0.08)\n'
        '-- (0.42,-0.22) -- (-0.42,-0.22) -- cycle;\n'
        '\\fill[droneShade] (-0.42,-0.22) -- (0.42,-0.22) -- (0.35,-0.08) -- (-0.35,-0.08) -- cycle;\n'
        '\\fill[droneBlue] (-0.22,0.18) -- (0.22,0.18) -- (0.15,0.26) -- (-0.15,0.26) -- cycle;\n'
        '\\end{scope}\n'
        '\\node[font=\\itshape\\bfseries\\LARGE, text=white, fill=textOutline, fill opacity=0.55, text opacity=1, inner sep=2pt, rounded corners=2pt] at ($(M1)+(1.25,-0.55)$) {$M_{1}$};\n'
        '\\begin{scope}[shift={(M2)}, scale=1.05]\n'
        '\\draw[droneDark, line width=3.2pt] (-0.38,0.12) -- (-0.98,0.38);\n'
        '\\draw[droneDark, line width=3.2pt] (0.38,0.12) -- (0.98,0.38);\n'
        '\\draw[droneGray, line width=3.2pt] (-0.35,-0.08) -- (-0.88,-0.28);\n'
        '\\draw[droneGray, line width=3.2pt] (0.35,-0.08) -- (0.88,-0.28);\n'
        '\\draw[droneDark, line width=2.0pt] (-0.38,-0.18) -- (-0.48,-0.68) -- (-0.12,-0.52);\n'
        '\\draw[droneDark, line width=2.0pt] (0.38,-0.18) -- (0.48,-0.68) -- (0.12,-0.52);\n'
        '\\fill[green!85!black] (-0.88,-0.32) circle (0.045);\n'
        '\\fill[red!85!black] (0.88,-0.32) circle (0.045);\n'
        '\\foreach \\rx/\\ry in {-0.98/0.44, 0.98/0.44, -0.88/-0.22, 0.88/-0.22} {\n'
        '\\fill[white, opacity=0.45] (\\rx,\\ry) ellipse [x radius=0.48, y radius=0.11];\n'
        '\\draw[droneDark!60, line width=0.6pt] (\\rx,\\ry) ellipse [x radius=0.48, y radius=0.11];\n'
        '\\fill[droneDark] (\\rx,\\ry) circle (0.06);\n'
        '}\n'
        '\\fill[droneDark] (-0.16,-0.30) rectangle (0.16,-0.56);\n'
        '\\fill[droneGray] (0.0,-0.45) circle (0.12);\n'
        '\\fill[black] (0.04,-0.45) circle (0.07);\n'
        '\\fill[lineCore] (0.06,-0.43) circle (0.02);\n'
        '\\fill[droneWhite]\n'
        '(-0.56,0.08) -- (-0.28,0.28) -- (0.28,0.28) -- (0.56,0.08)\n'
        '-- (0.42,-0.22) -- (-0.42,-0.22) -- cycle;\n'
        '\\draw[droneDark, line width=1.0pt]\n'
        '(-0.56,0.08) -- (-0.28,0.28) -- (0.28,0.28) -- (0.56,0.08)\n'
        '-- (0.42,-0.22) -- (-0.42,-0.22) -- cycle;\n'
        '\\fill[droneDark] (-0.42,-0.22) -- (0.42,-0.22) -- (0.35,-0.08) -- (-0.35,-0.08) -- cycle;\n'
        '\\fill[droneOrange] (-0.24,0.16) -- (0.24,0.16) -- (0.16,0.28) -- (-0.16,0.28) -- cycle;\n'
        '\\fill[droneOrange] (-0.52,0.04) -- (-0.30,-0.06) -- (-0.36,-0.14) -- (-0.56,0.02) -- cycle;\n'
        '\\end{scope}\n'
        '\\node[font=\\itshape\\bfseries\\LARGE, text=white, fill=textOutline, fill opacity=0.55, text opacity=1, inner sep=2pt, rounded corners=2pt] at ($(M2)+(1.25,-0.65)$) {$M_{2}$};\n'
        '\\node[font=\\bfseries\\Large, text=white, fill=grassDark, fill opacity=0.65, text opacity=1, inner sep=2pt, rounded corners=2pt] at (10.4,0.65) {mặt đất $(Oxy)$};\n'
        '\\end{tikzpicture}\n'
        '}\n'
        '\\end{center}'
        % (xA, yA, zA, xB, yB, zB)
    )

    noidungcauhoi = (
        'Trong một buổi diễn tập bay kiểm tra hành lang an toàn lưới điện tại một khu vực đất trống bằng phẳng trên địa bàn tỉnh Lạng Sơn, '
        'người ta thiết lập hệ trục tọa độ $Oxyz$ trong không gian với mặt phẳng $(Oxy)$ là mặt đất bằng phẳng, trục $Oz$ hướng thẳng đứng lên trời (đơn vị trên mỗi trục là mét; hình vẽ bên). '
        'Tại thời điểm $t = 0$ (giây), hệ thống giám sát ghi nhận hai thiết bị bay không người lái (drone) bắt đầu bay thẳng đều với vectơ vận tốc không đổi: '
        'Drone thứ nhất xuất phát từ vị trí $A(%s; %s; %s)$ với vectơ vận tốc $\\vec{v}_1 = (%s; %s; %s)\\text{ (m/s)}$; '
        'Drone thứ hai xuất phát từ vị trí $B(%s; %s; %s)$ với vectơ vận tốc $\\vec{v}_2 = (%s; %s; %s)\\text{ (m/s)}$. '
        'Để kiểm soát an toàn chống va chạm, hệ thống điều khiển trung tâm tính toán khoảng cách ngắn nhất giữa hai drone trong khoảng thời gian $%s$ giây đầu tiên ($0 \\le t \\le %s$), '
        'biết sau $t$ giây vị trí $M_1, M_2$ của hai drone thỏa mãn $\\overrightarrow{AM_1} = t\\vec{v}_1$ và $\\overrightarrow{BM_2} = t\\vec{v}_2$. '
        'Hỏi khoảng cách ngắn nhất giữa hai drone trong khoảng thời gian đó là bao nhiêu mét?\n'
        '%s\n'
        % (
            xA, yA, zA, v1x, v1y, v1z,
            xB, yB, zB, v2x, v2y, v2z,
            T_total, T_total, hinh_ve
        )
    )

    loigiai = (
        'Tại thời điểm $t$ giây ($0 \\le t \\le %s$), tọa độ của hai drone là:\\\\\n'
        '- $M_1(%s; %s; %s)$,\\\\\n'
        '- $M_2(%s; %s; %s)$.\\\\\n'
        'Khi đó vectơ $\\overrightarrow{M_1 M_2} = \\left(%s;\\, %s;\\, %s\\right)$.\\\\\n'
        'Bình phương khoảng cách giữa hai drone tại thời điểm $t$ là:\n'
        '$$M_1 M_2^2 = (%s)^2 + (%s)^2 + (%s)^2 = %s = %s(t - %s)^2 + %s.$$\n'
        'Với $t \\in [0; %s]$, ta có $M_1 M_2^2 \\ge %s$, dấu bằng xảy ra khi $t = %s \\in [0; %s]$.\\\\\n'
        'Vậy khoảng cách ngắn nhất giữa hai drone trong $%s$ giây đầu tiên là $\\min M_1 M_2 = \\sqrt{%s} = %s\\text{ (m)}$.'
    ) % (
        T_total,
        fmt_lin_t(xA, v1x), fmt_lin_t(yA, v1y), fmt_lin_t(zA, v1z),
        fmt_lin_t(xB, v2x), fmt_lin_t(yB, v2y), fmt_lin_t(zB, v2z),
        mx_tex, my_tex, mz_tex,
        mx_tex, my_tex, mz_tex, poly_f_tex, a_q, t0, d_min_sq,
        T_total, d_min_sq, t0, T_total,
        T_total, d_min_sq, d_min
    )

    dapan = ' \\shortans[0]{$%s$} ' % d_min

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

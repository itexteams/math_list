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


def bt_dang28_p4_b2_c1_ds12(self):
    # Random hệ số tỉ lệ tọa độ k và độ dài thực tế mỗi đơn vị trục (mét)
    k = random.choice([1, 1, 2])
    unit_m = random.choice([50, 80, 100, 100, 120, 150, 200])

    x1_lbl, x2_lbl, x3_lbl, x4_lbl, x5_lbl = 1 * k, 5 * k, 8 * k, 9 * k, 11 * k
    y1_lbl, y2_lbl, y3_lbl = 5 * k, 7 * k, 8 * k

    # Hàm bậc ba y = f(x) đạt cực tiểu tại (k; 5k) và cực đại tại (5k; 8k)
    a_coef = Rational(-3, 32 * (k ** 2))
    b_coef = Rational(27, 32 * k)
    c_coef = Rational(-45, 32)
    d_coef = Rational(181 * k, 32)
    f_expr = a_coef * (x ** 3) + b_coef * (x ** 2) + c_coef * x + d_coef
    f_tex = latex(f_expr)

    # Phương trình đường thẳng Delta qua (9k; 7k) và (11k; 0): 7x + 2y - 77k = 0
    rhs_const = 77 * k
    delta_tex = "7x + 2y - %s = 0" % rhs_const

    # Tìm điểm M trên đoạn [0; 8k] có khoảng cách đến Delta nhỏ nhất
    xM_expr = k * (3 + Rational(2, 3) * sp.sqrt(37))
    xM_tex = latex(sp.simplify(xM_expr))
    xM_dec = Decimal(str(sp.N(xM_expr, 25))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    xM_approx_str = str(xM_dec).replace('.', ',')

    g_expr = rhs_const - 7 * x - 2 * f_expr
    g_min_expr = sp.simplify(g_expr.subs(x, xM_expr))
    d_min_expr = sp.simplify(g_min_expr / sp.sqrt(53))
    real_dist_dec = (Decimal(str(sp.N(d_min_expr, 25))) * Decimal(unit_m)).quantize(
        Decimal('1'), rounding=ROUND_HALF_UP
    )
    real_dist_int = int(real_dist_dec)

    d_min_dec = Decimal(str(sp.N(d_min_expr, 25))).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)
    d_min_approx_str = str(d_min_dec).replace('.', ',')

    # Hình vẽ TikZ giữ nguyên hình dạng công viên như mã người dùng cung cấp, sửa điểm (9;7) đúng trên Delta
    tikz_hinh = (
        "\\begin{center}\n"
        "\\scalebox{0.52}{\n"
        "\\begin{tikzpicture}[x=1cm,y=1cm, line cap=round, line join=round, >=stealth]\n"
        "\\definecolor{mysky}{RGB}{125,205,255}\n"
        "\\definecolor{mywater}{RGB}{95,180,235}\n"
        "\\definecolor{mywaterlight}{RGB}{150,215,250}\n"
        "\\definecolor{mylime}{RGB}{192,235,88}\n"
        "\\definecolor{mygrass}{RGB}{145,212,62}\n"
        "\\definecolor{mydarkgreen}{RGB}{38,125,38}\n"
        "\\definecolor{myroad}{RGB}{120,128,140}\n"
        "\\definecolor{myroadlight}{RGB}{242,242,242}\n"
        "\\definecolor{mypath}{RGB}{242,222,188}\n"
        "\\definecolor{mypooledge}{RGB}{205,210,215}\n"
        "\\definecolor{mybluecurve}{RGB}{0,55,235}\n"
        "\\definecolor{mybenchwood}{RGB}{205,125,60}\n"
        "\\definecolor{mybenchdark}{RGB}{45,50,60}\n"
        "\\definecolor{mylamp}{RGB}{40,45,60}\n"
        "\\definecolor{mypink}{RGB}{245,145,195}\n"
        "\\definecolor{myyellow}{RGB}{250,220,70}\n"
        "\\definecolor{myroof}{RGB}{235,105,65}\n"
        "\\definecolor{mygazebo}{RGB}{240,240,240}\n"
        "\\def\\drawtree#1#2#3{\n"
        "\\begin{scope}[shift={(#1,#2)}, scale=#3]\n"
        "\\fill[brown!60!black] (-0.12,-0.8) rectangle (0.12,0.0);\n"
        "\\fill[mydarkgreen!80!black] (0,0.25) circle (0.65);\n"
        "\\fill[mydarkgreen!90!mylime] (-0.35,0.35) circle (0.42);\n"
        "\\fill[mydarkgreen!90!mylime] (0.35,0.32) circle (0.44);\n"
        "\\fill[mygrass!85!mylime] (0,0.62) circle (0.45);\n"
        "\\fill[mylime!85!white] (-0.15,0.75) circle (0.22);\n"
        "\\end{scope}\n"
        "}\n"
        "\\def\\drawflowers#1#2#3{\n"
        "\\begin{scope}[shift={(#1,#2)}]\n"
        "\\fill[mydarkgreen!85!black] (0,0) ellipse (0.55 and 0.35);\n"
        "\\fill[mydarkgreen!70!mygrass] (-0.15,0.12) ellipse (0.38 and 0.25);\n"
        "\\fill[mydarkgreen!70!mygrass] (0.2,0.08) ellipse (0.35 and 0.22);\n"
        "\\foreach \\dx/\\dy in {-0.28/0.12, -0.05/0.22, 0.18/0.15, 0.32/0.02, -0.18/-0.05, 0.08/-0.08}{\n"
        "\\fill[#3] (\\dx,\\dy) circle (0.075);\n"
        "\\fill[myyellow] (\\dx,\\dy) circle (0.028);\n"
        "}\n"
        "\\end{scope}\n"
        "}\n"
        "\\def\\drawlamp#1#2{\n"
        "\\begin{scope}[shift={(#1,#2)}]\n"
        "\\draw[mylamp, line width=2.4pt] (0,0) -- (0,1.05);\n"
        "\\draw[mylamp, line width=1.8pt] (-0.12,0) -- (0.12,0);\n"
        "\\draw[fill=myyellow!90!white, draw=mylamp, line width=1.1pt] "
        "(-0.12,1.05) -- (-0.16,1.42) -- (0.16,1.42) -- (0.12,1.05) -- cycle;\n"
        "\\draw[fill=mylamp] (-0.2,1.42) -- (0,1.62) -- (0.2,1.42) -- cycle;\n"
        "\\end{scope}\n"
        "}\n"
        "\\def\\drawbench#1#2#3{\n"
        "\\begin{scope}[shift={(#1,#2)}, rotate=#3]\n"
        "\\fill[mybenchdark] (-0.38,-0.02) rectangle (-0.28,-0.22);\n"
        "\\fill[mybenchdark] (0.28,-0.02) rectangle (0.38,-0.22);\n"
        "\\fill[mybenchwood, draw=brown!60!black, line width=0.6pt] (-0.48,0.0) rectangle (0.48,0.16);\n"
        "\\fill[mybenchwood!90!white, draw=brown!60!black, line width=0.6pt] (-0.45,0.18) rectangle (0.45,0.34);\n"
        "\\end{scope}\n"
        "}\n"
        "\\clip (-1.0,-1.5) rectangle (13.6,9.8);\n"
        "\\fill[mygrass!75!mylime] (-1.0,-1.5) rectangle (13.6,9.8);\n"
        "\\fill[mysky] (3.0,8.5) rectangle (6.5,9.8);\n"
        "\\fill[mysky] (10.5,8.5) rectangle (13.6,9.8);\n"
        "\\fill[mypath] (-1.0,9.8) -- (0.3,9.8)\n"
        ".. controls (0.2,8.9) and (1.0,8.6) .. (2.5,8.55)\n"
        ".. controls (4.2,8.5) and (5.8,8.55) .. (7.2,8.1)\n"
        ".. controls (7.9,7.85) and (8.4,7.4) .. (8.7,6.9) -- (8.9,7.7)\n"
        ".. controls (8.4,8.2) and (7.8,8.65) .. (7.0,8.95)\n"
        ".. controls (5.5,9.35) and (3.8,9.35) .. (2.0,9.3)\n"
        ".. controls (1.1,9.3) and (0.7,9.5) .. (0.8,9.8) -- cycle;\n"
        "\\fill[mypath] (-1.0,-1.5) -- (13.6,-1.5) -- (13.6,-0.2)\n"
        ".. controls (10.5,0.2) and (7.0,0.2) .. (3.5,0.1)\n"
        ".. controls (1.2,0.0) and (-0.2,-0.1) .. (-1.0,0.0) -- cycle;\n"
        "\\fill[mygrass!80!mylime] (-1.0,-1.5) -- (3.0,-1.5) .. controls (1.5,-1.0) and (0.0,-0.8) .. (-1.0,-0.9) -- cycle;\n"
        "\\fill[mygrass!80!mylime] (4.5,-1.5) -- (13.6,-1.5) -- (13.6,-0.8) .. controls (10.0,-0.6) and (7.0,-1.0) .. (4.5,-1.5) -- cycle;\n"
        "\\begin{scope}\n"
        "\\clip (0.0,0.0) -- (0.0,6.4)\n"
        ".. controls (0.25,5.3) and (0.65,5.0) .. (1.0,5.0)\n"
        ".. controls (2.0,5.0) and (3.5,8.0) .. (5.0,8.0)\n"
        ".. controls (6.5,8.0) and (7.4,5.0) .. (8.0,0.0) -- cycle;\n"
        "\\fill[mywater] (0,0) rectangle (8.2,8.2);\n"
        "\\foreach \\y in {0.4,0.85,1.3,1.75,2.2,2.65,3.1,3.55,4.0,4.45,4.9,5.35,5.8,6.25,6.7,7.15,7.6}{\n"
        "\\foreach \\x in {0.2,1.1,2.0,2.9,3.8,4.7,5.6,6.5,7.4}{\n"
        "\\pgfmathsetmacro{\\rx}{\\x + 0.15*sin(\\y*60)}\n"
        "\\draw[mywaterlight, opacity=0.65, line width=1.2pt] "
        "(\\rx,\\y) .. controls ++(0.2,0.06) and ++(-0.2,0.06) .. ++(0.55,0);\n"
        "}\n"
        "}\n"
        "\\end{scope}\n"
        "\\draw[line width=5.5pt, mypooledge] "
        "(0.0,6.4) .. controls (0.25,5.3) and (0.65,5.0) .. (1.0,5.0)\n"
        ".. controls (2.0,5.0) and (3.5,8.0) .. (5.0,8.0)\n"
        ".. controls (6.5,8.0) and (7.4,5.0) .. (8.0,0.0);\n"
        "\\draw[line width=1.0pt, gray!75] "
        "(0.0,6.4) .. controls (0.25,5.3) and (0.65,5.0) .. (1.0,5.0)\n"
        ".. controls (2.0,5.0) and (3.5,8.0) .. (5.0,8.0)\n"
        ".. controls (6.5,8.0) and (7.4,5.0) .. (8.0,0.0);\n"
        "\\foreach \\p in {(0.35,0.05),(1.4,0.05),(3.1,0.05),(8.45,0.05),(9.5,0.05)}{\n"
        "\\foreach \\dx/\\dy in {-0.14/0.25, -0.04/0.35, 0.06/0.38, 0.16/0.28}{\n"
        "\\draw[mydarkgreen!85!black, line width=1.4pt] \\p -- ++(\\dx,\\dy);\n"
        "}\n"
        "}\n"
        "\\def\\roadw{0.85}\n"
        "\\fill[myroadlight] "
        "({11 - 0.2857*10 - \\roadw - 0.12}, 10) -- ({11 - 0.2857*10 + \\roadw + 0.12}, 10) -- "
        "({11 - 0.2857*(-2) + \\roadw + 0.12}, -2) -- ({11 - 0.2857*(-2) - \\roadw - 0.12}, -2) -- cycle;\n"
        "\\fill[myroad] "
        "({11 - 0.2857*10 - \\roadw}, 10) -- ({11 - 0.2857*10 + \\roadw}, 10) -- "
        "({11 - 0.2857*(-2) + \\roadw}, -2) -- ({11 - 0.2857*(-2) - \\roadw}, -2) -- cycle;\n"
        "\\draw[myroadlight, line width=2.2pt, dash pattern=on 8pt off 7pt] "
        "({11 - 0.2857*10}, 10) -- ({11 - 0.2857*(-2)}, -2);\n"
        "\\begin{scope}[shift={(11.8,7.0)}, scale=0.85]\n"
        "\\draw[fill=mygazebo, draw=gray!65, line width=0.8pt] "
        "(-1.1,-0.3) -- (-0.7,-0.75) -- (0.7,-0.75) -- (1.1,-0.3) -- (0.7,0.15) -- (-0.7,0.15) -- cycle;\n"
        "\\draw[fill=white, draw=gray!65, line width=0.8pt] "
        "(-0.9,-0.25) -- (-0.55,-0.6) -- (0.55,-0.6) -- (0.9,-0.25) -- (0.55,0.1) -- (-0.55,0.1) -- cycle;\n"
        "\\foreach \\cx in {-0.65, -0.25, 0.25, 0.65}{\n"
        "\\fill[white, draw=gray!60, line width=0.6pt] (\\cx-0.06,-0.25) rectangle (\\cx+0.06,0.75);\n"
        "}\n"
        "\\draw[brown!65!black, line width=1.2pt] (-0.65,0.05) -- (0.65,0.05);\n"
        "\\draw[brown!65!black, line width=1.2pt] (-0.65,-0.12) -- (0.65,-0.12);\n"
        "\\draw[fill=myroof, draw=red!50!brown, line width=0.9pt] "
        "(-0.95,0.72) -- (0,1.45) -- (0.95,0.72) -- (0.5,0.52) -- (-0.5,0.52) -- cycle;\n"
        "\\draw[red!50!brown, line width=0.6pt] (0,1.45) -- (-0.45,0.53);\n"
        "\\draw[red!50!brown, line width=0.6pt] (0,1.45) -- (0.45,0.53);\n"
        "\\end{scope}\n"
        "\\drawtree{1.6}{9.3}{0.75}\n"
        "\\drawtree{4.2}{9.5}{0.75}\n"
        "\\drawtree{7.3}{8.7}{0.72}\n"
        "\\drawtree{10.0}{8.9}{1.05}\n"
        "\\drawtree{11.7}{4.8}{0.95}\n"
        "\\drawtree{8.0}{3.4}{0.70}\n"
        "\\drawflowers{3.0}{9.15}{mypink}\n"
        "\\drawflowers{10.2}{6.6}{mypink}\n"
        "\\drawflowers{12.8}{5.5}{mypink}\n"
        "\\drawflowers{12.0}{2.6}{mypink}\n"
        "\\drawflowers{-0.6}{2.1}{myyellow}\n"
        "\\drawflowers{0.1}{-1.0}{mypink}\n"
        "\\drawflowers{9.2}{-1.1}{white}\n"
        "\\drawflowers{8.2}{-0.9}{mypink}\n"
        "\\drawlamp{0.9}{7.6}\n"
        "\\drawlamp{7.9}{6.5}\n"
        "\\drawlamp{12.7}{2.6}\n"
        "\\drawbench{2.0}{8.85}{-4}\n"
        "\\drawbench{5.6}{8.85}{-6}\n"
        "\\drawbench{1.7}{-0.8}{-10}\n"
        "\\drawbench{5.2}{-0.8}{10}\n"
        "\\draw[white, line width=3.8pt, ->] (-0.75,0) -- (13.3,0);\n"
        "\\draw[black!90, line width=1.8pt, ->] (-0.75,0) -- (13.3,0);\n"
        "\\draw[white, line width=3.8pt, ->] (0,-0.8) -- (0,9.5);\n"
        "\\draw[black!90, line width=1.8pt, ->] (0,-0.8) -- (0,9.5);\n"
        "\\foreach \\xa/\\ya/\\xb/\\yb in {1/0/1/5, 5/0/5/8, 9/0/9/7, 0/5/1/5, 0/7/9/7, 0/8/5/8}{\n"
        "\\draw[white, line width=2.8pt] (\\xa,\\ya) -- (\\xb,\\yb);\n"
        "\\draw[black, dashed, line width=1.4pt, dash pattern=on 6pt off 4pt] (\\xa,\\ya) -- (\\xb,\\yb);\n"
        "}\n"
        "\\draw[white, line width=5.6pt] "
        "(0,6.4) .. controls (0.25,5.3) and (0.65,5.0) .. (1,5.0)\n"
        ".. controls (2.0,5.0) and (3.5,8.0) .. (5,8.0)\n"
        ".. controls (6.5,8.0) and (7.4,5.0) .. (8,0.0);\n"
        "\\draw[mybluecurve, line width=3.6pt] "
        "(0,6.4) .. controls (0.25,5.3) and (0.65,5.0) .. (1,5.0)\n"
        ".. controls (2.0,5.0) and (3.5,8.0) .. (5,8.0)\n"
        ".. controls (6.5,8.0) and (7.4,5.0) .. (8,0.0);\n"
        "\\foreach \\px/\\py in {1/5, 5/8, 9/7, 8/0, 11/0}{\n"
        "\\fill[mybluecurve] (\\px,\\py) circle (0.15);\n"
        "\\draw[black, line width=1.1pt] (\\px,\\py) circle (0.15);\n"
        "}\n"
        "\\node[font=\\Large\\bfseries\\itshape] at (13.0,0.45) {$x$};\n"
        "\\node[font=\\Large\\bfseries\\itshape] at (0.42,9.2) {$y$};\n"
        "\\node[font=\\Large\\bfseries\\itshape] at (-0.38,-0.42) {$O$};\n"
        "\\foreach \\px/\\lx in {1/__X1__, 5/__X2__, 8/__X3__, 9/__X4__, 11/__X5__}{\n"
        "\\node[font=\\Large\\bfseries, fill=white, fill opacity=0.45, text opacity=1, inner sep=1pt, rounded corners=2pt] "
        "at (\\px,-0.48) {$\\lx$};\n"
        "}\n"
        "\\foreach \\py/\\ly in {5/__Y1__, 7/__Y2__, 8/__Y3__}{\n"
        "\\node[font=\\Large\\bfseries, fill=white, fill opacity=0.45, text opacity=1, inner sep=1pt, rounded corners=2pt] "
        "at (-0.38,\\py) {$\\ly$};\n"
        "}\n"
        "\\coordinate (roadpt) at ({11 - 0.2857*3.2}, 3.2);\n"
        "\\draw[white, line width=3.5pt] (roadpt) -- ++(0.95,0.6);\n"
        "\\draw[black, line width=1.6pt] (roadpt) -- ++(0.95,0.6) node[above right=1pt, font=\\Large\\bfseries, inner sep=1pt] {$\\Delta$};\n"
        "\\end{tikzpicture}\n"
        "}\n"
        "\\end{center}\n"
    )
    tikz_hinh = (
        tikz_hinh
        .replace("__X1__", str(x1_lbl))
        .replace("__X2__", str(x2_lbl))
        .replace("__X3__", str(x3_lbl))
        .replace("__X4__", str(x4_lbl))
        .replace("__X5__", str(x5_lbl))
        .replace("__Y1__", str(y1_lbl))
        .replace("__Y2__", str(y2_lbl))
        .replace("__Y3__", str(y3_lbl))
    )

    noidungcauhoi = (
        "Một hồ nước nhân tạo được xây dựng trong công viên giải trí. Trong hệ trục tọa độ $Oxy$ như hình vẽ, "
        "đường bờ hồ được mô hình hóa bởi một phần đồ thị của hàm số bậc ba $y = f(x) = ax^3 + bx^2 + cx + d$ "
        "với $0 \\le x \\le %s$.\\\\ \n"
        "Trong công viên có một con đường thẳng (kí hiệu là $\\Delta$), được minh họa trên cùng hệ trục. "
        "Biết mỗi đơn vị độ dài trên các trục tọa độ tương ứng với $%s\\text{ m}$ ngoài thực tế.\n"
        "%s"
        "a) Xác định công thức của hàm số $f(x)$ và viết phương trình đường thẳng $\\Delta$.\\\\ \n"
        "b) Ban quản lý công viên dự định xây dựng một bến thuyền tại điểm $M$ trên đường bờ hồ sao cho "
        "khoảng cách từ bến thuyền đến con đường $\\Delta$ là ngắn nhất. "
        "Xác định hoành độ của điểm $M$ và tính khoảng cách ngắn nhất đó trên thực tế "
        "(làm tròn đến hàng đơn vị của mét).\n"
    ) % (x3_lbl, unit_m, tikz_hinh)

    # Tính các hệ số cho bước giải tay đại số trong lời giải
    denom_a = 32 * (k ** 2)
    f_factored_c2 = 9 * k
    f_factored_c1 = 15 * (k ** 2)
    val_at_1 = 7 * (k ** 3)
    val_at_5 = -25 * (k ** 3)
    diff_k3 = -32 * (k ** 3)
    df_tex = latex(sp.diff(f_expr, x))
    g_min_approx_dec = Decimal(str(sp.N(g_min_expr, 25))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    g_min_approx_str = str(g_min_approx_dec).replace('.', ',')

    k_vec_tex = "" if k == 1 else str(k)

    loigiai = (
        "a) Quan sát đồ thị, đường bờ hồ là một phần đồ thị hàm bậc ba $y = f(x) = ax^3 + bx^2 + cx + d$ "
        "có hai điểm cực trị là $(%s; %s)$ và $(%s; %s)$.\\\\ \n"
        "Vì $f'(%s) = 0$ và $f'(%s) = 0$ nên $f'(x) = 3a(x - %s)(x - %s) = 3a(x^2 - %s x + %s)$, "
        "suy ra $f(x) = a(x^3 - %s x^2 + %s x) + d$.\\\\ \n"
        "Do đồ thị đi qua $(%s; %s)$ và $(%s; %s)$ nên ta có hệ:\\\\ \n"
        "$\\begin{cases} f(%s) = %s a + d = %s \\\\ f(%s) = %s a + d = %s \\end{cases} "
        "\\Leftrightarrow \\begin{cases} %s a = -3 \\cdot %s \\\\[6pt] d = %s - %s a \\end{cases} "
        "\\Leftrightarrow \\begin{cases} a = %s \\\\[6pt] d = %s \\end{cases}$. "
        "Vậy $f(x) = %s$ ($0 \\le x \\le %s$).\\\\ \n"
        "Đường thẳng $\\Delta$ đi qua $(%s; %s)$ và $(%s; 0)$, có vectơ chỉ phương $\\vec{u} = (-%s; -%s) = -%s(2; 7)$, "
        "nên nhận $\\vec{n} = (7; 2)$ làm vectơ pháp tuyến và có phương trình $7(x - %s) + 2(y - 0) = 0 \\Leftrightarrow %s$.\\\\ \n"
        "b) Với $M(x; f(x))$ trên bờ hồ ($0 \\le x \\le %s$), do $M$ nằm về phía trái $\\Delta$ nên $%s - 7x - 2f(x) > 0$. "
        "Khoảng cách từ $M$ đến $\\Delta$ là $d(M, \\Delta) = \\dfrac{|7x + 2f(x) - %s|}{\\sqrt{7^2 + 2^2}} = \\dfrac{g(x)}{\\sqrt{53}}$, "
        "với $g(x) = %s - 7x - 2f(x)$ trên $[0; %s]$.\\\\ \n"
        "Ta có $g'(x) = -7 - 2f'(x) = -7 - 2\\left(%s\\right) = 0 \\Leftrightarrow f'(x) = -\\dfrac{7}{2} "
        "\\Leftrightarrow x = %s \\in [0; %s]$ (loại nghiệm $x = %s < 0$).\\\\ \n"
        "Vì trên $(0; x_M)$ có $g'(x) < 0$ và trên $(x_M; %s)$ có $g'(x) > 0$ nên $g(x)$ đạt giá trị nhỏ nhất tại "
        "$x_M = %s \\approx %s$, khi đó $g(x_M) \\approx %s$ và $d_{\\min} = \\dfrac{g(x_M)}{\\sqrt{53}} \\approx %s$.\\\\ \n"
        "Vậy khoảng cách ngắn nhất trên thực tế là $d_{\\text{thực tế}} \\approx %s \\cdot %s \\approx %s\\text{ (m)}$."
    ) % (
        x1_lbl, y1_lbl, x2_lbl, y3_lbl,
        x1_lbl, x2_lbl, x1_lbl, x2_lbl, 6 * k, 5 * (k ** 2),
        f_factored_c2, f_factored_c1,
        x1_lbl, y1_lbl, x2_lbl, y3_lbl,
        x1_lbl, val_at_1, y1_lbl, x2_lbl, val_at_5, y3_lbl,
        diff_k3, k, y1_lbl, val_at_1,
        latex(a_coef), latex(d_coef),
        f_tex, x3_lbl,
        x4_lbl, y2_lbl, x5_lbl, 2 * k, 7 * k, k_vec_tex,
        x5_lbl, delta_tex,
        x3_lbl, rhs_const,
        rhs_const,
        rhs_const, x3_lbl,
        df_tex,
        xM_tex, x3_lbl, latex(sp.simplify(k * (3 - Rational(2, 3) * sp.sqrt(37)))),
        x3_lbl, xM_tex, xM_approx_str, g_min_approx_str, d_min_approx_str,
        d_min_approx_str, unit_m, real_dist_int,
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

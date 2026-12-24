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
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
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


def bt_dang34_p3_b3_c1_hh12(self):
    def _frac_tex(val):
        f = Fraction(val)
        if f.denominator == 1:
            return str(f.numerator)
        if f.numerator < 0:
            return '-\\dfrac{%s}{%s}' % (-f.numerator, f.denominator)
        return '\\dfrac{%s}{%s}' % (f.numerator, f.denominator)

    def _lin_t(c0, c1):
        if c1 == 0:
            return str(c0)
        if c1 < 0:
            mag = '' if c1 == -1 else str(-c1)
            return '%s - %st' % (c0, mag)
        mag = '' if c1 == 1 else str(c1)
        return '%s + %st' % (c0, mag)

    def _quad_t(a_coef, b_coef, c_coef):
        b_sign = '-' if b_coef < 0 else '+'
        c_sign = '-' if c_coef < 0 else '+'
        return '%st^2 %s %st %s %s' % (a_coef, b_sign, abs(b_coef), c_sign, abs(c_coef))

    while True:
        x_d = randint(9, 17)
        y_d = randint(1, 6)
        z_d = randint(8, 14)

        x_e = randint(1, x_d - 5)
        y_e = randint(y_d + 6, 20)
        z_e = randint(z_d + 3, 21)

        u1 = x_e - x_d
        u2 = y_e - y_d
        u3 = z_e - z_d

        a_q = u1 * u1 + u2 * u2 + u3 * u3
        b_q = 2 * (x_d * u1 + y_d * u2 + z_d * u3)
        c_q = x_d * x_d + y_d * y_d + z_d * z_d

        t0 = Fraction(-b_q, 2 * a_q)
        if not (Fraction(1, 30) <= t0 <= Fraction(29, 30)):
            continue

        x0 = x_d + u1 * t0
        y0 = y_d + u2 * t0
        z0 = z_d + u3 * t0
        t_sum = x0 + y0 + z0

        dec_val = Decimal(t_sum.numerator) / Decimal(t_sum.denominator)
        frac_tenth = (dec_val * 10) % 1
        if Decimal('0.47') <= frac_tenth <= Decimal('0.53'):
            continue

        dec_round = dec_val.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        ans_str = str(dec_round).replace('.', ',')
        if not ans_str.endswith(',0') and len(ans_str) <= 4:
            break

    hinhve = (
        '\n\\begin{center}\n'
        '\\scalebox{0.58}{\n'
        '\\begin{tikzpicture}[x=1cm,y=1cm,line cap=round,line join=round]\n'
        '\\definecolor{mySkyTop}{RGB}{176,222,247}\n'
        '\\definecolor{mySkyBottom}{RGB}{224,244,252}\n'
        '\\definecolor{myCloud}{RGB}{255,255,255}\n'
        '\\definecolor{myCloudEdge}{RGB}{142,188,212}\n'
        '\\definecolor{mySun}{RGB}{255,222,102}\n'
        '\\definecolor{mySunEdge}{RGB}{238,186,62}\n'
        '\\definecolor{myHillFar}{RGB}{162,212,158}\n'
        '\\definecolor{myHillMid}{RGB}{122,182,106}\n'
        '\\definecolor{myHillLight}{RGB}{178,220,108}\n'
        '\\definecolor{myGrass}{RGB}{154,202,86}\n'
        '\\definecolor{myLine}{RGB}{38,68,94}\n'
        '\\definecolor{myPlaneBody}{RGB}{246,250,253}\n'
        '\\definecolor{myPlaneBlue}{RGB}{138,196,232}\n'
        '\\definecolor{myPlaneDark}{RGB}{72,106,132}\n'
        '\\path[use as bounding box] (0,0) rectangle (15.0,11.8);\n'
        '\\shade[top color=mySkyTop, bottom color=mySkyBottom] (0,2.5) rectangle (15.0,11.8);\n'
        '\\fill[white,opacity=0.65]\n'
        '(0,3.2) .. controls (0.8,5.6) and (2.2,5.8) .. (2.6,4.2)\n'
        '.. controls (3.4,4.8) and (4.2,4.6) .. (4.8,3.2) -- (0,3.2) -- cycle;\n'
        '\\fill[white,opacity=0.65]\n'
        '(10.8,3.2) .. controls (11.6,4.5) and (12.8,4.4) .. (13.4,5.4)\n'
        '.. controls (14.2,5.9) and (14.8,5.4) .. (15.0,4.8) -- (15.0,3.2) -- cycle;\n'
        '\\begin{scope}[shift={(13.25,10.05)}]\n'
        '\\fill[mySun] (0,0) circle (0.45);\n'
        '\\draw[mySunEdge,line width=1.1pt] (0,0) circle (0.45);\n'
        '\\foreach \\a in {0,36,...,324}{\n'
        '\\draw[mySunEdge,line width=1.2pt] ({0.60*cos(\\a)},{0.60*sin(\\a)}) -- ({0.82*cos(\\a)},{0.82*sin(\\a)});\n'
        '}\n'
        '\\end{scope}\n'
        '\\def\\fluffycloud#1#2#3{%\n'
        '\\begin{scope}[shift={(#1,#2)},scale=#3]\n'
        '\\fill[myCloud]\n'
        '(-1.6,0) -- (1.6,0)\n'
        '.. controls (1.85,0.0) and (1.85,0.45) .. (1.45,0.52)\n'
        '.. controls (1.40,1.02) and (0.95,1.18) .. (0.62,0.98)\n'
        '.. controls (0.42,1.58) and (-0.42,1.62) .. (-0.65,1.02)\n'
        '.. controls (-1.05,1.18) and (-1.45,0.92) .. (-1.42,0.50)\n'
        '.. controls (-1.82,0.45) and (-1.85,0.0) .. (-1.6,0) -- cycle;\n'
        '\\draw[myCloudEdge,line width=1.0pt]\n'
        '(-1.6,0) -- (1.6,0)\n'
        '.. controls (1.85,0.0) and (1.85,0.45) .. (1.45,0.52)\n'
        '.. controls (1.40,1.02) and (0.95,1.18) .. (0.62,0.98)\n'
        '.. controls (0.42,1.58) and (-0.42,1.62) .. (-0.65,1.02)\n'
        '.. controls (-1.05,1.18) and (-1.45,0.92) .. (-1.42,0.50)\n'
        '.. controls (-1.82,0.45) and (-1.85,0.0) .. (-1.6,0) -- cycle;\n'
        '\\end{scope}\n'
        '}\n'
        '\\fluffycloud{2.55}{8.95}{0.95}\n'
        '\\fluffycloud{4.90}{7.20}{0.60}\n'
        '\\fluffycloud{12.15}{9.30}{0.88}\n'
        '\\fill[myHillFar]\n'
        '(0,2.6) .. controls (1.2,3.6) and (2.6,3.1) .. (3.8,3.6)\n'
        '.. controls (5.0,4.2) and (6.4,3.4) .. (7.6,3.6)\n'
        '.. controls (9.2,4.0) and (10.6,3.5) .. (12.0,3.8)\n'
        '.. controls (13.4,4.2) and (14.4,3.8) .. (15.0,4.0)\n'
        '-- (15.0,1.8) -- (0,1.8) -- cycle;\n'
        '\\draw[myPlaneDark!60,line width=0.6pt]\n'
        '(0,2.6) .. controls (1.2,3.6) and (2.6,3.1) .. (3.8,3.6)\n'
        '.. controls (5.0,4.2) and (6.4,3.4) .. (7.6,3.6)\n'
        '.. controls (9.2,4.0) and (10.6,3.5) .. (12.0,3.8)\n'
        '.. controls (13.4,4.2) and (14.4,3.8) .. (15.0,4.0);\n'
        '\\fill[myHillMid]\n'
        '(10.8,2.8) .. controls (12.2,4.3) and (13.8,4.6) .. (15.0,3.9)\n'
        '-- (15.0,2.2) -- (10.8,2.2) -- cycle;\n'
        '\\draw[myLine!70,line width=0.6pt]\n'
        '(10.8,2.8) .. controls (12.2,4.3) and (13.8,4.6) .. (15.0,3.9);\n'
        '\\fill[myHillMid]\n'
        '(0,2.1) .. controls (0.4,2.8) and (0.9,2.7) .. (1.2,2.2) -- (0,2.2) -- cycle;\n'
        '\\shade[top color=myHillLight, bottom color=myGrass]\n'
        '(0,0) -- (0,2.9) .. controls (3.0,3.7) and (6.5,3.5) .. (7.8,3.55)\n'
        '.. controls (10.5,3.6) and (13.0,3.3) .. (15.0,3.15)\n'
        '-- (15.0,0) -- cycle;\n'
        '\\foreach \\gx/\\gy in {1.3/1.8, 3.2/2.3, 4.7/1.2, 9.6/2.3, 11.7/1.4} {\n'
        '\\draw[myHillMid,line width=1.1pt] (\\gx,\\gy) -- ++(-0.12,0.16);\n'
        '\\draw[myHillMid,line width=1.1pt] (\\gx+0.05,\\gy) -- ++(0.02,0.20);\n'
        '\\draw[myHillMid,line width=1.1pt] (\\gx+0.12,\\gy) -- ++(0.14,0.15);\n'
        '}\n'
        '\\fill[white,opacity=0.32]\n'
        '(13.5,0.6) .. controls (13.55,1.0) and (13.65,1.05) .. (14.0,1.1)\n'
        '.. controls (13.65,1.15) and (13.55,1.2) .. (13.5,1.6)\n'
        '.. controls (13.45,1.2) and (13.35,1.15) .. (13.0,1.1)\n'
        '.. controls (13.35,1.05) and (13.45,1.0) .. (13.5,0.6) -- cycle;\n'
        '\\coordinate (O) at (7.30,3.42);\n'
        '\\draw[myLine,line width=1.6pt,-{Straight Barb[length=3.2mm,width=2.8mm]}] (O) -- (7.30,10.65);\n'
        '\\draw[myLine,line width=1.6pt,-{Straight Barb[length=3.2mm,width=2.8mm]}] (O) -- (0.75,0.72);\n'
        '\\draw[myLine,line width=1.6pt,-{Straight Barb[length=3.2mm,width=2.8mm]}] (O) -- (14.65,3.28);\n'
        '\\node[myLine,font=\\itshape\\Large] at (7.78,10.35) {z};\n'
        '\\node[myLine,font=\\itshape\\Large] at (0.55,1.15) {x};\n'
        '\\node[myLine,font=\\itshape\\Large] at (14.55,3.72) {y};\n'
        '\\node[myLine,font=\\itshape\\Large] at (7.22,2.52) {O};\n'
        '\\node[myLine,font=\\large] at (2.50,0.58) {Hướng nam};\n'
        '\\node[myLine,font=\\large] at (13.45,2.75) {Hướng đông};\n'
        '\\begin{scope}[shift={(7.32,3.48)}]\n'
        '\\fill[myLine!30,opacity=0.45] (0,-0.32) ellipse [x radius=0.50, y radius=0.10];\n'
        '\\fill[myPlaneBlue!60] (-0.36,-0.30) rectangle (0.36,-0.20);\n'
        '\\draw[myLine,line width=1.0pt] (-0.36,-0.30) rectangle (0.36,-0.20);\n'
        '\\fill[myPlaneBody] (-0.18,-0.20) -- (0.18,-0.20) -- (0.10,0.08) -- (-0.10,0.08) -- cycle;\n'
        '\\draw[myLine,line width=1.0pt] (-0.18,-0.20) -- (0.18,-0.20) -- (0.10,0.08) -- (-0.10,0.08) -- cycle;\n'
        '\\begin{scope}[shift={(0.0,0.22)},rotate=-35]\n'
        '\\fill[myPlaneBody] (-0.42,0.05) arc [start angle=180, end angle=360, x radius=0.42, y radius=0.22] -- cycle;\n'
        '\\fill[myPlaneBlue!55] (0,0.05) ellipse [x radius=0.42, y radius=0.14];\n'
        '\\draw[myLine,line width=1.1pt] (-0.42,0.05) arc [start angle=180, end angle=360, x radius=0.42, y radius=0.22];\n'
        '\\draw[myLine,line width=1.1pt] (0,0.05) ellipse [x radius=0.42, y radius=0.14];\n'
        '\\draw[myLine,line width=1.0pt] (0,0.05) -- (0,0.44);\n'
        '\\fill[myPlaneBlue] (0,0.46) circle (0.06);\n'
        '\\draw[myLine,line width=0.9pt] (0,0.46) circle (0.06);\n'
        '\\end{scope}\n'
        '\\end{scope}\n'
        '\\draw[myLine,line width=1.2pt] (7.75,4.15) arc [start angle=70, end angle=-10, radius=0.35];\n'
        '\\draw[myLine,line width=1.2pt] (7.80,4.36) arc [start angle=70, end angle=-10, radius=0.58];\n'
        '\\draw[myLine,line width=1.2pt] (7.86,4.58) arc [start angle=70, end angle=-10, radius=0.82];\n'
        '\\begin{scope}[shift={(1.58,4.05)},rotate=17,scale=0.95]\n'
        '\\fill[myPlaneBlue] (-0.98,0.10) -- (-1.35,0.68) -- (-1.12,0.66) -- (-0.62,0.14) -- cycle;\n'
        '\\draw[myLine,line width=0.95pt] (-0.98,0.10) -- (-1.35,0.68) -- (-1.12,0.66) -- (-0.62,0.14) -- cycle;\n'
        '\\fill[myPlaneBody] (-1.05,-0.01) -- (-1.42,-0.16) -- (-1.18,-0.18) -- (-0.82,-0.06) -- cycle;\n'
        '\\draw[myLine,line width=0.85pt] (-1.05,-0.01) -- (-1.42,-0.16) -- (-1.18,-0.18) -- (-0.82,-0.06) -- cycle;\n'
        '\\fill[myPlaneBody]\n'
        '(-1.25,0.03) .. controls (-0.95,0.16) and (0.35,0.22) .. (0.95,0.13)\n'
        '.. controls (1.28,0.08) and (1.38,-0.02) .. (1.20,-0.10)\n'
        '.. controls (0.85,-0.20) and (-0.65,-0.16) .. (-1.25,-0.05) -- cycle;\n'
        '\\draw[myLine,line width=1.0pt]\n'
        '(-1.25,0.03) .. controls (-0.95,0.16) and (0.35,0.22) .. (0.95,0.13)\n'
        '.. controls (1.28,0.08) and (1.38,-0.02) .. (1.20,-0.10)\n'
        '.. controls (0.85,-0.20) and (-0.65,-0.16) .. (-1.25,-0.05) -- cycle;\n'
        '\\fill[myPlaneBlue] (0.72,0.13) -- (1.06,0.06) -- (1.00,-0.01) -- (0.68,0.03) -- cycle;\n'
        '\\draw[myLine,line width=0.75pt] (0.72,0.13) -- (1.06,0.06) -- (1.00,-0.01) -- (0.68,0.03) -- cycle;\n'
        '\\foreach \\wx in {-0.45,-0.26,-0.07,0.12,0.31,0.50}{\n'
        '\\fill[myPlaneBlue] (\\wx,0.06) circle (0.038);\n'
        '\\draw[myLine,line width=0.4pt] (\\wx,0.06) circle (0.038);\n'
        '}\n'
        '\\fill[myPlaneBody] (0.18,-0.06) -- (-0.62,-0.62) -- (-0.38,-0.64) -- (0.48,-0.10) -- cycle;\n'
        '\\draw[myLine,line width=0.95pt] (0.18,-0.06) -- (-0.62,-0.62) -- (-0.38,-0.64) -- (0.48,-0.10) -- cycle;\n'
        '\\end{scope}\n'
        '\\coordinate (E) at (12.35,7.48);\n'
        '\\draw[myLine,line width=1.5pt,dashed] (2.82,4.45) -- (3.85,4.78);\n'
        '\\draw[myLine,line width=1.6pt] (3.85,4.78) -- (E);\n'
        '\\fill[myLine] (E) circle (0.11);\n'
        '\\node[myLine,font=\\itshape\\Large] at (1.58,5.32) {D};\n'
        '\\node[myLine,font=\\itshape\\Large] at (12.22,8.02) {E};\n'
        '\\end{tikzpicture}\n'
        '}\n'
        '\\end{center}'
    )

    mx_t = _lin_t(x_d, u1)
    my_t = _lin_t(y_d, u2)
    mz_t = _lin_t(z_d, u3)
    om2_t = _quad_t(a_q, b_q, c_q)
    t0_tex = _frac_tex(t0)
    x0_tex = _frac_tex(x0)
    y0_tex = _frac_tex(y0)
    z0_tex = _frac_tex(z0)
    tsum_tex = _frac_tex(t_sum)

    noidungcauhoi = (
        'Người ta đã dùng một radar để theo dõi hành trình của một chiếc máy bay. '
        'Trong không gian $Oxyz$ (đơn vị: kilômét), gốc $O$ trùng với vị trí đặt radar, '
        'mặt phẳng $(Oxy)$ trùng với mặt đất (được coi là phẳng) với trục $Ox$ hướng về phía nam, '
        'trục $Oy$ hướng về phía đông và trục $Oz$ hướng thẳng đứng lên trời. '
        'Một máy bay đang bay thẳng từ điểm $D$ đến điểm $E$. '
        'Điểm $D$ cách radar $%s\\text{ km}$ về phía nam và $%s\\text{ km}$ về phía đông, đồng thời cách mặt đất $%s\\text{ km}$. '
        'Điểm $E$ cách radar $%s\\text{ km}$ về phía nam và $%s\\text{ km}$ về phía đông, đồng thời cách mặt đất $%s\\text{ km}$. '
        'Gọi $M(x_0; y_0; z_0)$ là vị trí trên đoạn đường bay và gần radar nhất. '
        'Tính giá trị $T = x_0 + y_0 + z_0$ (kết quả làm tròn đến hàng phần chục).%s'
    ) % (x_d, y_d, z_d, x_e, y_e, z_e, hinhve)

    b_q_paren = '(%s)' % b_q if b_q < 0 else str(b_q)
    loigiai = (
        'Theo đề bài, trong hệ trục tọa độ $Oxyz$, ta có tọa độ các điểm $D(%s; %s; %s)$ và $E(%s; %s; %s)$.\\\\\n'
        'Suy ra vectơ $\\overrightarrow{DE} = (%s; %s; %s)$.\\\\\n'
        'Vì $M(x_0; y_0; z_0)$ nằm trên đoạn thẳng $DE$ nên tồn tại số thực $t \\in [0; 1]$ sao cho '
        '$\\overrightarrow{DM} = t\\overrightarrow{DE}$.\\\\\n'
        'Khi đó $M\\left(%s;\\; %s;\\; %s\\right)$.\\\\\n'
        'Bình phương khoảng cách từ radar $O(0; 0; 0)$ đến điểm $M$ là:\\\\\n'
        '$OM^2 = (%s)^2 + (%s)^2 + (%s)^2 = %s$.\\\\\n'
        'Xét hàm số $g(t) = %s$ trên đoạn $[0; 1]$.\\\\\n'
        'Vì $a = %s > 0$ và đỉnh của parabol có hoành độ $t = -\\dfrac{%s}{2 \\cdot %s} = %s \\in (0; 1)$ '
        'nên hàm số $g(t)$ đạt giá trị nhỏ nhất trên $[0; 1]$ tại $t = %s$.\\\\\n'
        'Do đó, vị trí $M$ trên đoạn đường bay gần radar nhất ứng với $t = %s$, có tọa độ là:\\\\\n'
        '$x_0 = %s$; $\\;y_0 = %s$; $\\;z_0 = %s$.\\\\\n'
        'Vậy $T = x_0 + y_0 + z_0 = %s \\approx %s$.'
    ) % (
        x_d, y_d, z_d, x_e, y_e, z_e,
        u1, u2, u3,
        mx_t, my_t, mz_t,
        mx_t, my_t, mz_t, om2_t,
        om2_t,
        a_q, b_q_paren, a_q, t0_tex, t0_tex,
        t0_tex,
        x0_tex, y0_tex, z0_tex,
        tsum_tex, ans_str,
    )

    dapan = ' \\shortans[0]{$%s$} ' % (ans_str)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content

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


def bt_dang89_p3_b2_c1_ds12(self):
    def _cbrt_tex(n_val):
        k = int(round(n_val ** (1.0 / 3.0)))
        if k ** 3 == n_val:
            return str(k)
        out_coef = 1
        rem = n_val
        p = 2
        while p * p * p <= rem:
            while rem % (p * p * p) == 0:
                out_coef *= p
                rem //= (p * p * p)
            p += 1
        if out_coef == 1:
            return '\\sqrt[3]{%s}' % rem
        return '%s\\sqrt[3]{%s}' % (out_coef, rem)

    candidates = []
    for h_xe in (2, 3):
        for h_mai in range(h_xe + 5, 16):
            h = h_mai - h_xe
            for w in range(5, 13):
                val_approx = (h ** (2.0 / 3.0) + w ** (2.0 / 3.0)) ** 1.5
                frac_tenth = (val_approx * 10.0) % 1.0
                if 0.47 <= frac_tenth <= 0.53:
                    continue
                if abs((val_approx * 10.0) % 10.0) < 0.05 or abs((val_approx * 10.0) % 10.0 - 10.0) < 0.05:
                    continue
                candidates.append((h_mai, w, h_xe, h))

    while True:
        h_mai, w, h_xe, h = random.choice(candidates)
        val_exact = (sp.Rational(h) ** sp.Rational(2, 3) + sp.Rational(w) ** sp.Rational(2, 3)) ** sp.Rational(3, 2)
        dec_30 = Decimal(str(sp.N(val_exact, 30)))
        frac_tenth = (dec_30 * 10) % 1
        if Decimal('0.47') <= frac_tenth <= Decimal('0.53'):
            continue
        dec_round = dec_30.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        ans_str = str(dec_round).replace('.', ',')
        if not ans_str.endswith(',0') and len(ans_str) <= 4:
            break

    w2 = w * w
    w2h = w2 * h
    x0_tex = _cbrt_tex(w2h)

    hinh1 = (
        '\\scalebox{0.31}{\n'
        '\\begin{tikzpicture}[x=1cm,y=1cm,line cap=round,line join=round]\n'
        '\\definecolor{skyTop}{RGB}{106,166,214}\n'
        '\\definecolor{skyBottom}{RGB}{242,232,208}\n'
        '\\definecolor{mycloud}{RGB}{250,244,230}\n'
        '\\definecolor{mycloudshadow}{RGB}{216,208,192}\n'
        '\\definecolor{mybrick}{RGB}{176,108,78}\n'
        '\\definecolor{mybrickdark}{RGB}{126,72,50}\n'
        '\\definecolor{mybricklight}{RGB}{198,132,98}\n'
        '\\definecolor{mywindow}{RGB}{92,114,116}\n'
        '\\definecolor{mywindowframe}{RGB}{68,54,44}\n'
        '\\definecolor{myroof}{RGB}{118,84,64}\n'
        '\\definecolor{myroofdark}{RGB}{84,58,44}\n'
        '\\definecolor{mywood}{RGB}{138,84,56}\n'
        '\\definecolor{mywooddark}{RGB}{88,50,34}\n'
        '\\definecolor{mywagon}{RGB}{172,72,44}\n'
        '\\definecolor{mywagondark}{RGB}{114,46,28}\n'
        '\\definecolor{myhorse1}{RGB}{204,174,132}\n'
        '\\definecolor{myhorse2}{RGB}{126,76,48}\n'
        '\\definecolor{myuniform}{RGB}{52,58,64}\n'
        '\\definecolor{myhat}{RGB}{188,158,92}\n'
        '\\definecolor{myground}{RGB}{204,186,158}\n'
        '\\definecolor{mygrounddark}{RGB}{158,140,116}\n'
        '\\definecolor{myline}{RGB}{64,46,38}\n'
        '\\definecolor{mydistant}{RGB}{206,198,184}\n'
        '\\definecolor{mydistant2}{RGB}{184,176,164}\n'
        '\\path[use as bounding box] (-10.0,-5.1) rectangle (10.0,10.0);\n'
        '\\shade[top color=skyTop, bottom color=skyBottom] (-10.0,-4.6) rectangle (10.0,10.0);\n'
        '\\begin{scope}[opacity=0.65]\n'
        '\\fill[mydistant] (-10.0,-4.6) rectangle (-9.1,0.4);\n'
        '\\fill[mydistant2] (-9.2,-4.6) rectangle (-8.1,-0.8);\n'
        '\\fill[mydistant] (-7.6,-4.6) rectangle (-5.8,0.8);\n'
        '\\fill[mydistant2] (-5.3,-4.6) rectangle (-4.0,-0.2);\n'
        '\\fill[mydistant] (-3.5,-4.6) rectangle (-2.5,0.2);\n'
        '\\fill[mydistant2] (-2.2,-4.6) rectangle (-1.0,-1.2);\n'
        '\\fill[mydistant] (-0.6,-4.6) rectangle (0.6,-0.5);\n'
        '\\fill[mydistant2] (0.9,-4.6) rectangle (2.1,-1.6);\n'
        '\\fill[mydistant] (2.2,-4.6) rectangle (3.1,-0.1);\n'
        '\\end{scope}\n'
        '\\fill[mybrick!75!mydistant] (-10.0,-4.6) -- (-10.0,-0.4) -- (-8.9,-0.8) -- (-8.9,-4.6) -- cycle;\n'
        '\\fill[mybrick!60!mydistant] (-8.9,-4.6) -- (-8.9,-1.8) -- (-7.8,-2.1) -- (-7.8,-4.6) -- cycle;\n'
        '\\begin{scope}\n'
        '\\fill[mycloudshadow, opacity=0.45] (-6.0,6.6) ellipse [x radius=2.7, y radius=0.95];\n'
        '\\fill[mycloud] (-6.2,7.1) ellipse [x radius=2.4, y radius=1.05];\n'
        '\\fill[mycloud] (-5.3,7.8) ellipse [x radius=1.5, y radius=1.05];\n'
        '\\fill[mycloud] (-7.1,7.5) ellipse [x radius=1.3, y radius=0.90];\n'
        '\\fill[mycloud] (-4.1,6.9) ellipse [x radius=1.1, y radius=0.65];\n'
        '\\fill[mycloud] (-8.2,6.8) ellipse [x radius=1.1, y radius=0.60];\n'
        '\\fill[mycloud] (-0.6,8.2) ellipse [x radius=1.1, y radius=0.50];\n'
        '\\fill[mycloud] (-0.4,8.6) ellipse [x radius=0.65, y radius=0.55];\n'
        '\\fill[mycloud] (-8.8,3.6) ellipse [x radius=1.8, y radius=0.75];\n'
        '\\fill[mycloud] (-9.2,4.1) ellipse [x radius=1.1, y radius=0.65];\n'
        '\\fill[mycloud, opacity=0.85] (-1.8,4.6) ellipse [x radius=1.5, y radius=0.45];\n'
        '\\fill[mycloud, opacity=0.75] (1.2,5.3) ellipse [x radius=1.2, y radius=0.38];\n'
        '\\end{scope}\n'
        '\\fill[mybrick] (2.9,-4.6) rectangle (10.0,10.0);\n'
        '\\draw[myline, line width=0.8pt] (2.9,-4.6) -- (2.9,10.0);\n'
        '\\foreach \\y in {-4.2,-3.85,...,9.8}{\n'
        '\\draw[mybrickdark, opacity=0.14, line width=0.25pt] (2.9,\\y) -- (10.0,\\y);\n'
        '}\n'
        '\\fill[black, opacity=0.26] (2.9,0.2) -- (10.0,0.2) -- (10.0,-2.9) -- (2.9,-0.8) -- cycle;\n'
        '\\def\\window#1#2{%\n'
        '\\begin{scope}\n'
        '\\fill[mywindowframe] (#1-0.05,#2-0.05) rectangle (#1+0.47,#2+0.78);\n'
        '\\fill[mywindow] (#1,#2) rectangle (#1+0.42,#2+0.72);\n'
        '\\fill[white, opacity=0.18] (#1+0.04,#2+0.42) -- (#1+0.20,#2+0.64) -- (#1+0.20,#2+0.22) -- cycle;\n'
        '\\draw[mywindowframe, line width=0.45pt] (#1,#2+0.36) -- (#1+0.42,#2+0.36);\n'
        '\\draw[mywindowframe, line width=0.45pt] (#1+0.21,#2) -- (#1+0.21,#2+0.72);\n'
        '\\draw[mybrickdark, line width=0.8pt] (#1-0.04,#2+0.75) arc [start angle=180, end angle=0, x radius=0.25, y radius=0.12];\n'
        '\\end{scope}%\n'
        '}\n'
        '\\foreach \\yy in {-4.1,-2.6,-1.1, 0.7,2.1,3.5,4.9,6.3,7.7,9.1}{\n'
        '\\foreach \\xx in {3.35, 4.30, 5.25, 6.20, 7.15, 8.10, 9.05}{\n'
        '\\window{\\xx}{\\yy}\n'
        '}\n'
        '}\n'
        '\\fill[myroofdark] (-1.1,0.15) -- (9.8,0.15) -- (9.1,-0.35) -- (-0.4,-0.35) -- cycle;\n'
        '\\draw[myline, line width=0.6pt] (-1.1,0.15) -- (9.8,0.15) -- (9.1,-0.35) -- (-0.4,-0.35) -- cycle;\n'
        '\\fill[myroof] (-1.35,0.20) rectangle (9.85,0.68);\n'
        '\\draw[myline, line width=0.8pt] (-1.35,0.20) rectangle (9.85,0.68);\n'
        '\\fill[myroofdark] (-1.45,0.68) rectangle (9.90,0.82);\n'
        '\\draw[myline, line width=0.7pt] (-1.45,0.68) rectangle (9.90,0.82);\n'
        '\\fill[myroof] (-1.05,-4.6) rectangle (-0.72,0.20);\n'
        '\\draw[myline, line width=0.7pt] (-1.05,-4.6) rectangle (-0.72,0.20);\n'
        '\\fill[myroofdark] (-1.12,-4.6) rectangle (-0.65,-4.35);\n'
        '\\fill[myroof!85!mydistant] (0.52,-4.35) rectangle (0.76,-0.25);\n'
        '\\draw[myline, line width=0.55pt] (0.52,-4.35) rectangle (0.76,-0.25);\n'
        '\\draw[myroofdark, line width=1.4pt] (-0.72,-0.55) arc [start angle=180, end angle=90, radius=0.45];\n'
        '\\draw[myroofdark, line width=1.2pt] (0.76,-0.75) arc [start angle=180, end angle=90, radius=0.35];\n'
        '\\coordinate (Lbot) at (-5.65,-3.25);\n'
        '\\coordinate (Ltop) at (2.90,6.65);\n'
        '\\draw[mywooddark, line width=2.6pt] ($(Lbot)+(-0.14,0.12)$) -- ($(Ltop)+(-0.14,0.12)$);\n'
        '\\draw[mywood, line width=2.6pt] ($(Lbot)+(0.14,-0.12)$) -- ($(Ltop)+(0.14,-0.12)$);\n'
        '\\foreach \\t in {0.03,0.06,...,0.97}{\n'
        '\\coordinate (R) at ($(Lbot)!\\t!(Ltop)$);\n'
        '\\draw[mywooddark, line width=1.1pt] ($(R)+(-0.14,0.12)$) -- ($(R)+(0.14,-0.12)$);\n'
        '}\n'
        '\\draw[myline, line width=0.5pt] (-6.5,-3.2) -- (Ltop);\n'
        '\\draw[myline, line width=0.5pt] (-7.5,-3.4) -- ($(Lbot)!0.65!(Ltop)$);\n'
        '\\fill[myground] (-10.0,-5.1) rectangle (10.0,-4.6);\n'
        '\\fill[myground!78!white] (-2.2,-4.6) -- (10.0,-4.6) -- (10.0,-4.85) -- (-2.6,-4.85) -- cycle;\n'
        '\\draw[mygrounddark, line width=0.6pt] (-10.0,-4.6) -- (10.0,-4.6);\n'
        '\\draw[mygrounddark, line width=0.5pt] (-2.6,-4.85) -- (10.0,-4.85);\n'
        '\\def\\horse#1#2#3{%\n'
        '\\begin{scope}[shift={(#1,#2)}, scale=0.88]\n'
        '\\fill[#3] (0,0) ellipse [x radius=0.72, y radius=0.36];\n'
        '\\draw[myline, line width=0.6pt] (0,0) ellipse [x radius=0.72, y radius=0.36];\n'
        '\\fill[#3] (-0.52,0.12) -- (-0.88,0.58) -- (-1.12,0.38) -- (-0.98,0.22) -- (-0.70,0.28) -- (-0.42,-0.08) -- cycle;\n'
        '\\draw[myline, line width=0.6pt] (-0.52,0.12) -- (-0.88,0.58) -- (-1.12,0.38) -- (-0.98,0.22) -- (-0.70,0.28);\n'
        '\\draw[myline, line width=1.6pt] (-0.48,-0.22) -- (-0.55,-0.95);\n'
        '\\draw[myline, line width=1.6pt] (-0.30,-0.22) -- (-0.28,-0.95);\n'
        '\\draw[myline, line width=1.6pt] (0.32,-0.22) -- (0.30,-0.95);\n'
        '\\draw[myline, line width=1.6pt] (0.50,-0.22) -- (0.60,-0.95);\n'
        '\\draw[myline, line width=1.5pt] (0.70,0.10) .. controls (0.92,-0.05) and (0.95,-0.45) .. (0.85,-0.68);\n'
        '\\end{scope}\n'
        '}\n'
        '\\horse{-8.25}{-3.76}{myhorse1}\n'
        '\\horse{-8.95}{-3.76}{myhorse1!90!white}\n'
        '\\horse{-6.65}{-3.76}{myhorse2}\n'
        '\\horse{-7.25}{-3.76}{myhorse2!85!black}\n'
        '\\draw[myline, line width=0.6pt] (-8.7,-3.75) -- (-6.0,-3.68);\n'
        '\\draw[myline, line width=0.6pt] (-7.1,-3.75) -- (-5.9,-3.62);\n'
        '\\begin{scope}[shift={(-4.85,-3.65)}]\n'
        '\\fill[black, opacity=0.20] (0.1,-0.92) ellipse [x radius=1.5, y radius=0.12];\n'
        '\\fill[mywagon] (-1.25,-0.25) rectangle (1.15,0.48);\n'
        '\\draw[myline, line width=0.8pt] (-1.25,-0.25) rectangle (1.15,0.48);\n'
        '\\fill[mywagondark] (-1.25,-0.25) rectangle (1.15,-0.05);\n'
        '\\draw[mywagon, line width=1.4pt] (-1.20,0.75) -- (1.10,0.75);\n'
        '\\foreach \\rx in {-1.15,-0.75,-0.35,0.05,0.45,0.85,1.08}{\n'
        '\\draw[mywagondark, line width=1.2pt] (\\rx,0.48) -- (\\rx,0.75);\n'
        '}\n'
        '\\foreach \\wx in {-0.95,-0.38}{\n'
        '\\draw[myline, line width=2.2pt] (\\wx,-0.52) circle (0.38);\n'
        '\\draw[mywagon, line width=1.2pt] (\\wx,-0.52) circle (0.38);\n'
        '\\foreach \\ang in {0,45,...,315}{\n'
        '\\draw[mywagondark, line width=0.6pt] (\\wx,-0.52) -- ++(\\ang:0.36);\n'
        '}\n'
        '\\fill[myline] (\\wx,-0.52) circle (0.07);\n'
        '}\n'
        '\\foreach \\wx in {0.42,1.12}{\n'
        '\\draw[myline, line width=2.6pt] (\\wx,-0.45) circle (0.48);\n'
        '\\draw[mywagon, line width=1.4pt] (\\wx,-0.45) circle (0.48);\n'
        '\\foreach \\ang in {0,45,...,315}{\n'
        '\\draw[mywagondark, line width=0.7pt] (\\wx,-0.45) -- ++(\\ang:0.46);\n'
        '}\n'
        '\\fill[myline] (\\wx,-0.45) circle (0.08);\n'
        '}\n'
        '\\end{scope}\n'
        '\\def\\firefighter#1#2{%\n'
        '\\begin{scope}[shift={(#1,#2)}, scale=0.85]\n'
        '\\fill[myuniform] (-0.16,0.0) -- (0.16,0.0) -- (0.20,0.68) -- (-0.20,0.68) -- cycle;\n'
        '\\draw[myline, line width=0.5pt] (-0.16,0.0) -- (0.16,0.0) -- (0.20,0.68) -- (-0.20,0.68) -- cycle;\n'
        '\\draw[myuniform, line width=2.6pt] (-0.08,0.0) -- (-0.10,-0.32);\n'
        '\\draw[myuniform, line width=2.6pt] (0.08,0.0) -- (0.10,-0.32);\n'
        '\\fill[myground!90!orange] (0,0.82) circle (0.13);\n'
        '\\fill[myhat] (-0.22,0.88) -- (0.22,0.88) -- (0.14,1.06) -- (-0.14,1.06) -- cycle;\n'
        '\\draw[myline, line width=0.5pt] (-0.22,0.88) -- (0.22,0.88) -- (0.14,1.06) -- (-0.14,1.06) -- cycle;\n'
        '\\end{scope}\n'
        '}\n'
        '\\firefighter{-6.18}{-4.32}\n'
        '\\firefighter{-3.75}{-3.22}\n'
        '\\firefighter{-3.20}{-4.32}\n'
        '\\end{tikzpicture}\n'
        '}'
    )

    hinh2 = (
        '\\scalebox{0.82}{\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (C) at (1.05,0.55);\n'
        '\\coordinate (B) at (4.50,0.55);\n'
        '\\coordinate (N) at (2.70,2.48);\n'
        '\\coordinate (M) at (4.50,2.48);\n'
        '\\coordinate (A) at (4.50,4.59);\n'
        '\\draw[line width=1.2pt] (-0.1,0) -- (7.4,0);\n'
        '\\foreach \\gx in {0.0,0.28,...,7.0}{\n'
        '\\draw[line width=0.8pt] (\\gx,0) -- (\\gx+0.16,-0.25);\n'
        '}\n'
        '\\draw[line width=1.0pt] (0.20,0) rectangle (2.30,0.55);\n'
        '\\node[font=\\itshape\\small] at (1.25,0.27) {Xe cứu hỏa};\n'
        '\\draw[line width=1.1pt] (4.50,0) rectangle (7.10,5.35);\n'
        '\\node[font=\\itshape\\small] at (6.05,3.55) {Tòa nhà};\n'
        '\\draw[line width=0.9pt] (2.70,0) -- (2.70,2.30);\n'
        '\\draw[line width=1.0pt] (2.70,2.30) rectangle (4.50,2.48);\n'
        '\\node[font=\\itshape\\small, above] at (3.60,2.48) {Mái che};\n'
        '\\draw[line width=1.0pt, dashed] (C) -- (B);\n'
        '\\draw[line width=1.3pt] (C) -- (A);\n'
        '\\node[font=\\itshape\\small, above left=-1pt] at (1.88,1.52) {Thang};\n'
        '\\draw[line width=0.6pt] (2.70,1.98) -- (4.50,1.98);\n'
        '\\node[font=\\itshape\\small, below=1pt] at (3.60,1.98) {$%s\\text{ m}$};\n'
        '\\draw[line width=0.6pt] (5.12,0) -- (5.12,2.48);\n'
        '\\node[font=\\itshape\\small, right=2pt] at (5.12,1.24) {$%s\\text{ m}$};\n'
        '\\fill (A) circle (1pt) node[right=2pt] {\\textbf{A}};\n'
        '\\fill (M) circle (1pt) node[right=2pt] {\\textbf{M}};\n'
        '\\fill (B) circle (1pt) node[right=2pt] {\\textbf{B}};\n'
        '\\fill (N) circle (1pt) node[above left=1pt] {\\textbf{N}};\n'
        '\\fill (C) circle (1pt) node[above=2pt] {\\textbf{C}};\n'
        '\\end{tikzpicture}\n'
        '}'
    ) % (w, h_mai)

    hinhve = (
        '\n\\begin{center}\n'
        '%s\n\\hspace{0.4cm}\n%s\n'
        '\\end{center}'
    ) % (hinh1, hinh2)

    noidungcauhoi = (
        'Hình bên dưới mô tả mặt cắt của một tòa nhà cao tầng vuông góc với mặt đất. '
        'Một chiếc thang được đặt từ xe cứu hỏa lên đến mặt tường phía trước của tòa nhà phải bắt qua phần mái che cao $%s\\text{ m}$ so với mặt đất, '
        'vùng mái này nhô ra $%s\\text{ m}$ so với tường và song song với mặt đất. '
        'Biết vị trí đặt thang của xe cứu hỏa cao hơn mặt đất là $%s\\text{ m}$. '
        'Hỏi độ dài ngắn nhất của chiếc thang để các lính cứu hỏa có thể thực hiện nhiệm vụ này là bao nhiêu mét (kết quả làm tròn đến hàng phần chục)?%s'
    ) % (h_mai, w, h_xe, hinhve)

    loigiai = (
        'Gọi các điểm $A$, $B$, $C$, $M$, $N$ như hình vẽ.\\\\\n'
        'Vì vị trí đặt thang $C$ cao hơn mặt đất $%s\\text{ m}$ và mái che cao hơn mặt đất $%s\\text{ m}$ nên:\\\\\n'
        '$BM = %s - %s = %s\\text{ (m)}$.\\\\\n'
        'Đặt $AM = x$ với $x > 0$ (đơn vị: mét). Khi đó $AB = AM + BM = x + %s$.\\\\\n'
        'Vì $MN // BC$ nên theo định lí Thalès trong $\\Delta ABC$, ta có:\\\\\n'
        '$\\dfrac{AM}{AB} = \\dfrac{MN}{BC} \\Rightarrow BC = \\dfrac{AB \\cdot MN}{AM} = \\dfrac{%s(x + %s)}{x}$.\\\\\n'
        'Áp dụng định lí Pythagore trong tam giác $ABC$ vuông tại $B$, độ dài chiếc thang là:\\\\\n'
        '$AC = \\sqrt{AB^2 + BC^2} = \\sqrt{(x + %s)^2 + \\dfrac{%s(x + %s)^2}{x^2}} = (x + %s)\\sqrt{1 + \\dfrac{%s}{x^2}}$.\\\\\n'
        'Xét hàm số $f(x) = (x + %s)\\sqrt{1 + \\dfrac{%s}{x^2}}$ trên khoảng $(0; +\\infty)$.\\\\\n'
        'Ta có đạo hàm:\\\\\n'
        '$f\'(x) = \\sqrt{1 + \\dfrac{%s}{x^2}} + (x + %s) \\cdot \\dfrac{-\\dfrac{%s}{x^3}}{\\sqrt{1 + \\dfrac{%s}{x^2}}} '
        '= \\dfrac{x^3 + %sx - %sx - %s}{x^3\\sqrt{1 + \\dfrac{%s}{x^2}}} '
        '= \\dfrac{x^3 - %s}{x^3\\sqrt{1 + \\dfrac{%s}{x^2}}}$.\\\\\n'
        'Cho $f\'(x) = 0 \\Leftrightarrow x^3 - %s = 0 \\Leftrightarrow x = %s$.\\\\\n'
        'Ta có bảng biến thiên:\n'
        '\\begin{center}\n'
        '\\begin{tikzpicture}\n'
        '\\tkzTabInit[espcl=3.0,lgt=1.5]\n'
        '{$x$/0.8,$f\'(x)$/0.7,$f(x)$/2.1}\n'
        '{$0$,$%s$,$+\\infty$}\n'
        '\\tkzTabLine{,-,0,+,}\n'
        '\\tkzTabVar{+/$+\\infty$,-/$f\\left(%s\\right)$,+/$+\\infty$}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        'Từ bảng biến thiên, độ dài ngắn nhất của chiếc thang đạt được khi $x = %s$, tức là:\\\\\n'
        '$AC_{\\min} = f\\left(%s\\right) = \\left(%s + %s\\right)\\sqrt{1 + \\dfrac{%s}{\\left(%s\\right)^2}} \\approx %s\\text{ (m)}$.\\\\\n'
        'Vậy độ dài ngắn nhất của chiếc thang là khoảng $%s\\text{ m}$.'
    ) % (
        h_xe, h_mai,
        h_mai, h_xe, h,
        h,
        w, h,
        h, w2, h, h, w2,
        h, w2,
        w2, h, w2, w2, w2, w2, w2h, w2, w2h, w2,
        w2h, x0_tex,
        x0_tex, x0_tex,
        x0_tex,
        x0_tex, x0_tex, h, w2, x0_tex, ans_str,
        ans_str,
    )

    dapan = ' \\shortans[0]{$%s$} ' % (ans_str)
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content

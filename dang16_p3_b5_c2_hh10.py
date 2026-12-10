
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


def bt_dang16_p3_b5_c2_hh10(self):
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        a = randint(1, 5)
        k = randint(2, 4)
        m = randint(2, 5)
        x_val = Rational((2 * k + 1) * a, m * (k + 2))
        number = Decimal(str(float(x_val)))
        kq_dec = number.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        kq = str(kq_dec).replace('.', ',')
        if kq.endswith(',00'):
            kq = kq[:-3]
        elif kq.endswith('0') and ',' in kq:
            kq = kq[:-1]
        bx, by = 0.0, 0.0
        cx, cy = 4.0, 0.0
        ax, ay = 2.0, 2.0 * math.sqrt(3)
        t_m = k / (k + 1)
        mx, my = bx + t_m * (cx - bx), by + t_m * (cy - by)
        t_n = 1 / m
        nx, ny = ax + t_n * (cx - ax), ay + t_n * (cy - ay)
        t_p = float(x_val) / a
        px, py = ax + t_p * (bx - ax), ay + t_p * (by - ay)
        amx, amy = mx - ax, my - ay
        t_i = ((px - ax) * amx + (py - ay) * amy) / (amx * amx + amy * amy)
        ix, iy = ax + t_i * amx, ay + t_i * amy
        ux, uy = ax - ix, ay - iy
        ulen = math.hypot(ux, uy)
        ux, uy = ux / ulen, uy / ulen
        vx, vy = nx - ix, ny - iy
        vlen = math.hypot(vx, vy)
        vx, vy = vx / vlen, vy / vlen
        s = 0.2
        r1x, r1y = ix + s * ux, iy + s * uy
        r2x, r2y = ix + s * (ux + vx), iy + s * (uy + vy)
        r3x, r3y = ix + s * vx, iy + s * vy
        hinh_tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[line width=1pt, scale=1]\n'
            '\\coordinate (A) at (%.3f,%.3f);\n'
            '\\coordinate (B) at (%.3f,%.3f);\n'
            '\\coordinate (C) at (%.3f,%.3f);\n'
            '\\coordinate (M) at (%.3f,%.3f);\n'
            '\\coordinate (N) at (%.3f,%.3f);\n'
            '\\coordinate (P) at (%.3f,%.3f);\n'
            '\\draw (A) -- (B) -- (C) -- cycle;\n'
            '\\draw (A) -- (M);\n'
            '\\draw (P) -- (N);\n'
            '\\draw (%.3f,%.3f) -- (%.3f,%.3f) -- (%.3f,%.3f);\n'
            '\\fill (A) circle (1.5pt) node[above] {$A$};\n'
            '\\fill (B) circle (1.5pt) node[left] {$B$};\n'
            '\\fill (C) circle (1.5pt) node[right] {$C$};\n'
            '\\fill (M) circle (1.5pt) node[below] {$M$};\n'
            '\\fill (N) circle (1.5pt) node[right] {$N$};\n'
            '\\fill (P) circle (1.5pt) node[left] {$P$};\n'
            '\\node[left] at (%.3f,%.3f) {$x$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}\n'
        ) % (ax, ay, bx, by, cx, cy, mx, my, nx, ny, px, py, r1x, r1y, r2x, r2y, r3x, r3y, (ax + px) / 2 - 0.1, (ay + py) / 2)
        a2_div_2 = Rational(a * a, 2)
        a3_div_2 = Rational(a ** 3, 2)
        coef_x1 = m * a * a
        coef_x2 = Rational(k * m * a * a, 2)
        coef_c2 = k * (a ** 3)
        noidungcauhoi = (
            'Cho tam giác $ABC$ đều cạnh $%s$. Lấy $M, N, P$ lần lượt nằm trên ba cạnh $BC, CA, AB$ sao cho $BM=%sMC$, $AC=%sAN$, $AP=x$ ($x>0$). Giá trị của $x$ để $AM$ vuông góc với $NP$ bằng bao nhiêu? (kết quả làm tròn đến hàng phần trăm).'
        ) % (a, k, m)
        loigiai_text = (
            'Đặt $\\begin{cases} \\overrightarrow{AB}=\\vec{b} \\\\ \\overrightarrow{AC}=\\vec{c} \\end{cases}$ thì ta có $|\\vec{b}|=|\\vec{c}|=%s$ và $\\vec{b}\\cdot\\vec{c}=%s\\cdot%s\\cdot\\cos 60^\\circ=%s$. \\\\ '
            'Ta có $\\overrightarrow{AM}=\\overrightarrow{AB}+\\overrightarrow{BM}=\\vec{b}+\\dfrac{%s}{%s}\\overrightarrow{BC}=\\vec{b}+\\dfrac{%s}{%s}(\\vec{c}-\\vec{b})=\\dfrac{1}{%s}(\\vec{b}+%s\\vec{c})$. \\\\ '
            '$\\overrightarrow{PN}=\\overrightarrow{AN}-\\overrightarrow{AP}=\\dfrac{1}{%s}\\overrightarrow{AC}-\\dfrac{x}{%s}\\overrightarrow{AB}=-\\dfrac{x}{%s}\\vec{b}+\\dfrac{1}{%s}\\vec{c}=\\dfrac{1}{%s}(-%sx\\vec{b}+%s\\vec{c})$. \\\\ '
            'Theo yêu cầu bài toán ta có $AM\\perp PN \\Leftrightarrow \\overrightarrow{AM}\\cdot\\overrightarrow{PN}=0 \\Leftrightarrow (\\vec{b}+%s\\vec{c})(-%sx\\vec{b}+%s\\vec{c})=0$ \\\\ '
            '$\\Leftrightarrow -%sx\\vec{b}^2+%s(\\vec{b}\\cdot\\vec{c})-%sx(\\vec{b}\\cdot\\vec{c})+%s\\vec{c}^2=0$ \\\\ '
            '$\\Leftrightarrow -%sx+%s-%sx+%s=0 \\Leftrightarrow x=%s \\approx %s$.'
        ) % (
            a, a, a, latex(a2_div_2),
            k, k + 1, k, k + 1, k + 1, k,
            m, a, a, m, m * a, m, a,
            k, m, a,
            m, a, k * m, k * a,
            coef_x1, latex(a3_div_2), latex(coef_x2), coef_c2, latex(x_val), kq
        )
        loigiai_text = loigiai_text.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
        loigiai = hinh_tikz + loigiai_text
        dapan = '\\shortans[0]{$%s$}\n' % (latex(kq))
    content = ('\\begin{minipage}{\\textwidth} \n'
    '\\begin{ex}\n'+ str(noidungcauhoi)+str(dapan)+
    '\\loigiai{ \n' +str(loigiai)+'}\n'
    '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac','\\dfrac')
    return content

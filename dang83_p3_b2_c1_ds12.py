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


def bt_dang83_p3_b2_c1_ds12(self):
    # Bộ ba Pytago (p, q, r) để d = p*u, L = q*u, v_t = m*r và v_min = m*p là số nguyên đẹp
    triples = [
        (3, 4, 5, [50, 60, 75, 80]),
        (4, 3, 5, [50, 60, 75, 80]),
        (5, 12, 13, [25, 30, 40]),
        (12, 5, 13, [20, 25, 30]),
        (8, 15, 17, [15, 20, 25]),
        (15, 8, 17, [15, 20, 25]),
        (7, 24, 25, [15, 20]),
    ]

    while True:
        p, q, r, u_pool = random.choice(triples)
        u = random.choice(u_pool)
        d = p * u
        L = q * u
        m_pool = [m_val for m_val in range(1, 6) if 10 <= m_val * r <= 55 and 6 <= m_val * p <= 16]
        if m_pool:
            m = random.choice(m_pool)
            v_t = m * r
            v_min = m * p
            break

    # Giá trị tối ưu x0 = d^2 / L và giá trị nhỏ nhất của f(x) = sqrt(d^2 + x^2)/(L + x)
    x0 = Rational(d * d, L)
    d2 = d * d
    f_min = Rational(d, r * u)
    sqrt_x0 = Rational(d * r, q)

    tikz_hinh = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.95, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (1.2,0);\n"
        "\\coordinate (B) at (1.2,2.6);\n"
        "\\coordinate (M) at (4.8,2.6);\n"
        "\\draw[line width=1pt] (-4.0,2.6)--(6.0,2.6);\n"
        "\\draw[line width=1pt] (-4.0,2.82)--(6.0,2.82);\n"
        "\\foreach \\t in {-3.8,-3.5,...,5.8} {\\draw[line width=0.8pt] (\\t,2.48)--(\\t,2.94);}\n"
        "\\fill[black, rounded corners=1pt] (-3.3,3.06) rectangle (-1.95,3.7);\n"
        "\\fill[white] (-3.15,3.34) rectangle (-2.88,3.52);\n"
        "\\fill[white] (-2.76,3.34) rectangle (-2.49,3.52);\n"
        "\\fill[white] (-2.37,3.34) rectangle (-2.1,3.52);\n"
        "\\fill[black, rounded corners=1pt] (-1.8,3.06) rectangle (-0.45,3.7);\n"
        "\\fill[white] (-1.65,3.34) rectangle (-1.38,3.52);\n"
        "\\fill[white] (-1.26,3.34) rectangle (-0.99,3.52);\n"
        "\\fill[white] (-0.87,3.34) rectangle (-0.6,3.52);\n"
        "\\fill[black] (-1.95,3.2) rectangle (-1.8,3.26);\n"
        "\\fill[black] (-0.45,3.2) rectangle (-0.3,3.26);\n"
        "\\fill[black] (-0.3,3.06)--(-0.3,3.7)--(0.42,3.7)--(0.42,3.52)--(0.8,3.52)--(0.8,3.74)--(0.95,3.74)--(0.95,3.52)--(1.02,3.52)--(1.2,3.14)--(1.2,3.06)--cycle;\n"
        "\\fill[white] (-0.15,3.36) rectangle (0.18,3.58);\n"
        "\\fill[white] (-0.22,3.16) rectangle (1.1,3.22);\n"
        "\\foreach \\wx in {-3.08,-2.72,-2.48,-2.15,-1.58,-1.22,-0.98,-0.65,-0.08,0.22,0.72,1.0} {\\fill[black] (\\wx,2.98) circle (0.08);}\n"
        "\\fill[black!45] (0.76,3.84) circle (0.05) (0.64,3.92) circle (0.07) (0.48,4.02) circle (0.09);\n"
        "\\draw[line width=0.9pt] (-3.3,3.92)..controls(-3.3,4.08)..(-3.05,4.08)--(-1.3,4.08)..controls(-1.05,4.08)..(-1.05,4.22)..controls(-1.05,4.08)..(-0.8,4.08)--(0.95,4.08)..controls(1.2,4.08)..(1.2,3.92);\n"
        "\\node[above] at (-1.05,4.24) {Đoàn tàu dài $%s\\text{ m}$};\n"
        "\\draw[line width=1pt, ->] (1.75,3.4)--(3.25,3.4) node[midway, above=3pt] {$%s\\text{ km/giờ}$};\n"
        "\\draw[line width=1pt, dashed] (B)--(A) node[midway, left=4pt] {$%s\\text{ m}$};\n"
        "\\draw[line width=0.8pt] (1.2,2.38)--(1.42,2.38)--(1.42,2.6);\n"
        "\\draw[line width=1pt] (A)--(M) node[midway, below=4pt, sloped] {Hướng chạy của bác An};\n"
        "\\fill (0.78,0.52) circle (0.09);\n"
        "\\draw[line width=1.2pt] (0.78,0.43)--(0.78,0.12);\n"
        "\\draw[line width=1.2pt] (0.78,0.12)--(0.67,-0.12) (0.78,0.12)--(0.89,-0.12);\n"
        "\\draw[line width=1.2pt] (0.78,0.34)--(0.66,0.2) (0.78,0.34)--(1.02,0.46);\n"
        "\\fill[black] (0.98,0.48)--(1.12,0.54)--(1.08,0.41)--cycle;\n"
        "\\fill (B) circle (2pt) node[above right=10pt] {$B$};\n"
        "\\fill (M) circle (2pt) node[above=10pt] {$M$};\n"
        "\\fill (A) circle (2pt);\n"
        "\\node[below=10pt] at (A) {$A$ (Bác An)};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (L, v_t, d)

    noidungcauhoi = (
        "Ngày trước, khi trên các đoàn tàu chưa có phương tiện liên lạc thuận tiện, nhân viên gác đường tàu đôi khi phải trực tiếp chuyển tín hiệu cho người phụ trách ở toa cuối. "
        "Bác An làm công việc ấy tại một đoạn đường ray thẳng.\\\\ \n"
        "Một hôm, bác An đứng tại điểm $A$, cách đường ray $%s\\text{ m}$. Gọi $B$ là chân đường vuông góc kẻ từ $A$ đến đường ray. "
        "Một đoàn tàu dài $%s\\text{ m}$ đang chạy thẳng đều với tốc độ $%s\\text{ km/giờ}$. "
        "Khi mũi tàu vừa đến $B$, bác An lập tức chạy thẳng đều đến điểm $M$ trên đường ray, nằm phía trước đoàn tàu theo chiều chuyển động. "
        "Bác An đến $M$ đúng lúc đuôi tàu vừa đến đó và trao tín hiệu cho người phụ trách ở toa cuối (tham khảo hình vẽ kèm theo).\n"
        "%s"
        "Hỏi bác An cần chạy với tốc độ nhỏ nhất là bao nhiêu $\\text{km/giờ}$ để kịp trao tín hiệu?\n"
    ) % (d, L, v_t, tikz_hinh)

    loigiai = (
        "Đặt $BM = x$ (đơn vị: mét, $x > 0$).\\\\ \n"
        "Quãng đường bác An chạy từ $A$ đến $M$ là $AM = \\sqrt{AB^2 + BM^2} = \\sqrt{%s + x^2}\\text{ (m)}$.\\\\ \n"
        "Vì mũi tàu bắt đầu ở $B$ và khi kết thúc thì đuôi tàu ở $M$ nên quãng đường đoàn tàu đã đi là $L + BM = %s + x\\text{ (m)}$.\\\\ \n"
        "Gọi $v\\text{ (km/giờ)}$ là tốc độ chạy của bác An. Do thời gian chạy của bác An bằng thời gian chuyển động của đoàn tàu nên tỉ số hai vận tốc bằng tỉ số hai quãng đường:\\\\ \n"
        "$\\dfrac{v}{%s} = \\dfrac{\\sqrt{%s + x^2}}{%s + x} \\Rightarrow v(x) = %s \\cdot \\dfrac{\\sqrt{%s + x^2}}{%s + x}$.\\\\ \n"
        "Xét hàm số $f(x) = \\dfrac{\\sqrt{%s + x^2}}{%s + x}$ trên khoảng $(0; +\\infty)$, ta có:\\\\ \n"
        "$f'(x) = \\dfrac{\\dfrac{x}{\\sqrt{%s + x^2}}(%s + x) - \\sqrt{%s + x^2}}{(%s + x)^2} "
        "= \\dfrac{%s x - %s}{(%s + x)^2\\sqrt{%s + x^2}}$.\\\\ \n"
        "Cho $f'(x) = 0 \\Leftrightarrow %s x - %s = 0 \\Leftrightarrow x = %s$.\\\\ \n"
        "Trên khoảng $\\left(0; %s\\right)$ có $f'(x) < 0$, trên khoảng $\\left(%s; +\\infty\\right)$ có $f'(x) > 0$.\\\\ \n"
        "Do đó $f(x)$ đạt giá trị nhỏ nhất trên $(0; +\\infty)$ tại $x = %s$ và giá trị nhỏ nhất bằng $f\\left(%s\\right) = \\dfrac{%s}{%s} = %s$.\\\\ \n"
        "Suy ra tốc độ nhỏ nhất bác An cần chạy là $v_{\\min} = %s \\cdot %s = %s\\text{ (km/giờ)}$."
    ) % (
        d2,
        L,
        v_t, d2, L, v_t, d2, L,
        d2, L,
        d2, L, d2, L, L, d2, L, d2,
        L, d2, latex(x0),
        latex(x0), latex(x0),
        latex(x0), latex(x0), latex(sqrt_x0), latex(L + x0), latex(f_min),
        v_t, latex(f_min), v_min,
    )

    dapan = ' \\shortans[0]{$%s$} ' % v_min

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

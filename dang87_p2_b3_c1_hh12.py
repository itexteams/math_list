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


def bt_dang87_p2_b3_c1_hh12(self):
    def _near_tie_100(dec_val):
        rem = (dec_val * 100) % 1
        return Decimal('0.47') <= rem <= Decimal('0.53')

    while True:
        lx = randint(3, 9)
        ly = randint(4, 10)
        lz = randint(5, 12)
        if len({lx, ly, lz}) < 3:
            continue

        dot_val = -lx * lx + ly * ly
        if abs(dot_val) < 6:
            continue

        obp_sq = lx * lx + ly * ly + lz * lz
        ac_sq = lx * lx + ly * ly
        cos_sym = sp.Rational(dot_val) / sp.sqrt(sp.Integer(obp_sq * ac_sq))
        theta_sym = sp.acos(cos_sym)
        theta_opp_sym = sp.pi - theta_sym

        th_dec = Decimal(str(sp.N(theta_sym, 30)))
        th_opp_dec = Decimal(str(sp.N(theta_opp_sym, 30)))
        if _near_tie_100(th_dec) or _near_tie_100(th_opp_dec):
            continue

        th_true_str = str(th_dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
        th_false_str = str(th_opp_dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)).replace('.', ',')
        if th_true_str != th_false_str:
            break

    while True:
        flag_a = random.choice([True, False])
        flag_b = random.choice([True, False])
        flag_c = random.choice([True, False])
        flag_d = random.choice([True, False])
        if 1 <= (flag_a + flag_b + flag_c + flag_d) <= 3:
            break

    if flag_a:
        stmt_a = 'Tọa độ $A(%s; 0; 0)$ và $C(0; %s; 0)$' % (lx, ly)
        da_a = '\\True ' + stmt_a
        giai_a = 'a) Đúng. Vì $A$ thuộc tia $Ox$, $OA = %s$ nên $A(%s; 0; 0)$; $C$ thuộc tia $Oy$, $OC = %s$ nên $C(0; %s; 0)$.' % (lx, lx, ly, ly)
    else:
        stmt_a = 'Tọa độ $A(0; %s; 0)$ và $C(%s; 0; 0)$' % (lx, ly)
        da_a = stmt_a
        giai_a = 'a) Sai. Vì $A$ thuộc tia $Ox$ nên $A(%s; 0; 0)$ và $C$ thuộc tia $Oy$ nên $C(0; %s; 0)$.' % (lx, ly)

    if flag_b:
        stmt_b = 'Tọa độ $B\'(%s; %s; %s)$' % (lx, ly, lz)
        da_b = '\\True ' + stmt_b
        giai_b = 'b) Đúng. Do $OABC.O\'A\'B\'C\'$ là hình hộp chữ nhật nên $B\'(%s; %s; %s)$.' % (lx, ly, lz)
    else:
        stmt_b = 'Tọa độ $B\'(%s; %s; 0)$' % (lx, ly)
        da_b = stmt_b
        giai_b = 'b) Sai. Tọa độ đúng của đỉnh $B\'$ là $B\'(%s; %s; %s)$ (còn $B(%s; %s; 0)$).' % (lx, ly, lz, lx, ly)

    if flag_c:
        shown_dot = dot_val
        da_c = '\\True $\\overrightarrow{OB\'} \\cdot \\overrightarrow{AC} = %s$' % shown_dot
        giai_c = (
            'c) Đúng. Ta có $\\overrightarrow{OB\'} = (%s; %s; %s)$ và $\\overrightarrow{AC} = (-%s; %s; 0)$.\\\\\n'
            'Suy ra $\\overrightarrow{OB\'} \\cdot \\overrightarrow{AC} = %s \\cdot (-%s) + %s \\cdot %s + %s \\cdot 0 = %s$.'
        ) % (lx, ly, lz, lx, ly, lx, lx, ly, ly, lz, dot_val)
    else:
        shown_dot = -dot_val
        da_c = '$\\overrightarrow{OB\'} \\cdot \\overrightarrow{AC} = %s$' % shown_dot
        giai_c = (
            'c) Sai. Ta có $\\overrightarrow{OB\'} = (%s; %s; %s)$ và $\\overrightarrow{AC} = (-%s; %s; 0)$.\\\\\n'
            'Suy ra $\\overrightarrow{OB\'} \\cdot \\overrightarrow{AC} = %s \\cdot (-%s) + %s \\cdot %s + %s \\cdot 0 = %s \\ne %s$.'
        ) % (lx, ly, lz, lx, ly, lx, lx, ly, ly, lz, dot_val, shown_dot)

    if flag_d:
        shown_th = th_true_str
        da_d = '\\True Góc giữa hai vectơ $\\overrightarrow{OB\'}$ và $\\overrightarrow{AC}$ bằng $%s$ radian (\\textit{làm tròn kết quả đến hàng phần trăm})' % shown_th
        giai_d = (
            'd) Đúng. Ta có $\\left|\\overrightarrow{OB\'}\\right| = \\sqrt{%s^2 + %s^2 + %s^2} = %s$ và '
            '$\\left|\\overrightarrow{AC}\\right| = \\sqrt{(-%s)^2 + %s^2 + 0^2} = %s$.\\\\\n'
            'Suy ra $\\cos\\left(\\overrightarrow{OB\'}, \\overrightarrow{AC}\\right) = '
            '\\dfrac{\\overrightarrow{OB\'} \\cdot \\overrightarrow{AC}}{\\left|\\overrightarrow{OB\'}\\right| \\cdot \\left|\\overrightarrow{AC}\\right|} = '
            '\\dfrac{%s}{%s \\cdot %s}$.\\\\\n'
            'Do đó $\\left(\\overrightarrow{OB\'}, \\overrightarrow{AC}\\right) \\approx %s$ radian.'
        ) % (
            lx, ly, lz, sp.latex(sp.sqrt(obp_sq)),
            lx, ly, sp.latex(sp.sqrt(ac_sq)),
            dot_val, sp.latex(sp.sqrt(obp_sq)), sp.latex(sp.sqrt(ac_sq)),
            th_true_str,
        )
    else:
        shown_th = th_false_str
        da_d = 'Góc giữa hai vectơ $\\overrightarrow{OB\'}$ và $\\overrightarrow{AC}$ bằng $%s$ radian (\\textit{làm tròn kết quả đến hàng phần trăm})' % shown_th
        giai_d = (
            'd) Sai. Ta có $\\left|\\overrightarrow{OB\'}\\right| = \\sqrt{%s^2 + %s^2 + %s^2} = %s$ và '
            '$\\left|\\overrightarrow{AC}\\right| = \\sqrt{(-%s)^2 + %s^2 + 0^2} = %s$.\\\\\n'
            'Suy ra $\\cos\\left(\\overrightarrow{OB\'}, \\overrightarrow{AC}\\right) = '
            '\\dfrac{\\overrightarrow{OB\'} \\cdot \\overrightarrow{AC}}{\\left|\\overrightarrow{OB\'}\\right| \\cdot \\left|\\overrightarrow{AC}\\right|} = '
            '\\dfrac{%s}{%s \\cdot %s}$.\\\\\n'
            'Do đó $\\left(\\overrightarrow{OB\'}, \\overrightarrow{AC}\\right) \\approx %s$ radian (không phải $%s$ radian).'
        ) % (
            lx, ly, lz, sp.latex(sp.sqrt(obp_sq)),
            lx, ly, sp.latex(sp.sqrt(ac_sq)),
            dot_val, sp.latex(sp.sqrt(obp_sq)), sp.latex(sp.sqrt(ac_sq)),
            th_true_str, shown_th,
        )

    hinhve = (
        '\n\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (-1.5,-1.5);\n'
        '\\coordinate (C) at (3.8,0);\n'
        '\\coordinate (B) at (2.3,-1.5);\n'
        '\\coordinate (Op) at (0,3.2);\n'
        '\\coordinate (Ap) at (-1.5,1.7);\n'
        '\\coordinate (Cp) at (3.8,3.2);\n'
        '\\coordinate (Bp) at (2.3,1.7);\n'
        '\\draw[line width=1pt, dashed] (O)--(A);\n'
        '\\draw[line width=1pt, dashed] (O)--(C);\n'
        '\\draw[line width=1pt, dashed] (O)--(Op);\n'
        '\\draw[line width=1pt, ->] (A)--(-2.15,-2.15) node[below right] {$x$};\n'
        '\\draw[line width=1pt, ->] (C)--(4.8,0) node[below] {$y$};\n'
        '\\draw[line width=1pt, ->] (Op)--(0,4.05) node[left] {$z$};\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(Cp)--(Op)--(Ap)--(A);\n'
        '\\draw[line width=1pt] (Ap)--(Bp)--(Cp);\n'
        '\\draw[line width=1pt] (B)--(Bp);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (A) circle (1pt) node[below right] {$A$};\n'
        '\\fill (B) circle (1pt) node[below] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (Op) circle (1pt) node[above right] {$O\'$};\n'
        '\\fill (Ap) circle (1pt) node[left] {$A\'$};\n'
        '\\fill (Bp) circle (1pt) node[below right] {$B\'$};\n'
        '\\fill (Cp) circle (1pt) node[above right] {$C\'$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
    )

    noidungcauhoi = (
        'Cho hình hộp chữ nhật $OABC.O\'A\'B\'C\'$ có $OA = %s$, $OC = %s$ và $OO\' = %s$. '
        'Chọn hệ tọa độ $Oxyz$ với $O$ là gốc tọa độ, $A$ thuộc tia $Ox$, $C$ thuộc tia $Oy$, '
        '$O\'$ thuộc tia $Oz$ và độ dài đơn vị trên mỗi trục bằng $1$, như hình bên:%s'
    ) % (lx, ly, lz, hinhve)

    loigiai = '%s\\\\\n%s\\\\\n%s\\\\\n%s' % (giai_a, giai_b, giai_c, giai_d)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choiceTFn \n'
        '{' + str(da_a) + '}\n'
        '{' + str(da_b) + '}\n'
        '{' + str(da_c) + '}\n'
        '{' + str(da_d) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content

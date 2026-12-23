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


def bt_dang85_p3_b2_c1_ds12(self):
    # Random AB = 2a (km) và khoảng cách MC = h (km) với h > a để điểm cực tiểu x0 = a/sqrt(3) luôn nằm trong (0; h)
    a = random.choice([2, 2, 3, 4, 5, 6])
    AB = 2 * a
    h = random.randint(a + 1, a + 6)
    a2 = a * a

    x0_expr = Rational(a, 1) * sp.sqrt(3) / 3
    x0_tex = latex(x0_expr)

    f0_val = h + 2 * a
    fh_expr = 2 * sp.sqrt(a2 + h * h)
    fh_tex = latex(fh_expr)

    fmin_expr = h + a * sp.sqrt(3)
    fmin_tex = latex(fmin_expr)

    # Làm tròn đến hàng phần trăm bằng Decimal ROUND_HALF_UP
    fmin_dec = Decimal(str(sp.N(fmin_expr, 25)))
    kq = fmin_dec.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    kq_str = str(kq).replace('.', ',')

    tikz_hinh = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]\n"
        "\\coordinate (A) at (-2.2,0);\n"
        "\\coordinate (B) at (2.2,0);\n"
        "\\coordinate (M) at (0,0);\n"
        "\\coordinate (I) at (0,1.25);\n"
        "\\coordinate (C) at (0,4.0);\n"
        "\\draw[line width=0.8pt, dashed, black!55] (C) .. controls (-0.62,2.5) and (-0.62,1.15) .. (-0.22,0);\n"
        "\\node[left] at (-0.58,2.05) {$%s\\text{ km}$};\n"
        "\\draw[line width=0.8pt, dashed, black!55] (A) .. controls (-1.1,-0.72) and (1.1,-0.72) .. (B);\n"
        "\\draw[line width=1pt, dashed] (A)--(B);\n"
        "\\draw[line width=1pt, dashed] (M)--(I);\n"
        "\\draw[line width=0.8pt] (0,0.22)--(-0.22,0.22)--(-0.22,0);\n"
        "\\draw[line width=1pt] (C)--(I);\n"
        "\\draw[line width=1pt] (I)--(A);\n"
        "\\draw[line width=1pt] (I)--(B);\n"
        "\\fill (A) circle (1.4pt) node[below left] {$A$};\n"
        "\\fill (B) circle (1.4pt) node[below right] {$B$};\n"
        "\\fill (M) circle (1.4pt) node[below] {$M$};\n"
        "\\fill (I) circle (1.4pt) node[right=2pt] {$I$};\n"
        "\\fill (C) circle (1.4pt) node[above] {$C$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % h

    noidungcauhoi = (
        "Hai nhà máy sản xuất đặt tại các vị trí $A$ và $B$ cách nhau $%s\\text{ km}$. "
        "Một nhà máy cung cấp nước được đặt ở vị trí $C$ nằm trên đường trung trực của đoạn thẳng $AB$, "
        "cách trung điểm $M$ của đoạn thẳng $AB$ một khoảng $%s\\text{ km}$. "
        "Người ta muốn làm một đường ống dẫn nước từ nhà máy nước $C$ đến một vị trí $I$ nằm giữa đoạn thẳng $MC$, "
        "sau đó chia ra hai nhánh dẫn tới hai nhà máy $A$ và $B$ (hình vẽ). "
        "Tổng độ dài đường ống dẫn nước nhỏ nhất bằng bao nhiêu $\\text{km}$? "
        "(Làm tròn kết quả cuối cùng đến hàng phần trăm).\n"
        "%s"
    ) % (AB, h, tikz_hinh)

    loigiai = (
        "Vì $M$ là trung điểm của đoạn thẳng $AB = %s\\text{ km}$ nên $MA = MB = %s\\text{ km}$.\\\\ \n"
        "Đặt $MI = x$ (đơn vị: $\\text{km}$, $0 < x < %s$). Vì $I$ nằm trên đoạn $MC = %s\\text{ km}$ nên $IC = %s - x\\text{ (km)}$.\\\\ \n"
        "Xét tam giác $MIA$ vuông tại $M$ và tam giác $MIB$ vuông tại $M$, ta có:\\\\ \n"
        "$IA = IB = \\sqrt{MA^2 + MI^2} = \\sqrt{%s + x^2}\\text{ (km)}$.\\\\ \n"
        "Tổng độ dài đường ống dẫn nước là:\\\\ \n"
        "$f(x) = IC + IA + IB = %s - x + 2\\sqrt{%s + x^2}$, với $x \\in (0; %s)$.\\\\ \n"
        "Xét hàm số $f(x) = %s - x + 2\\sqrt{%s + x^2}$ trên đoạn $[0; %s]$, ta có đạo hàm:\\\\ \n"
        "$f'(x) = -1 + \\dfrac{2x}{\\sqrt{%s + x^2}} = \\dfrac{2x - \\sqrt{%s + x^2}}{\\sqrt{%s + x^2}}$.\\\\ \n"
        "Cho $f'(x) = 0 \\Leftrightarrow 2x = \\sqrt{%s + x^2} \\Leftrightarrow \\begin{cases} x > 0 \\\\ 4x^2 = %s + x^2 \\end{cases} "
        "\\Leftrightarrow x = %s$ (thỏa mãn $0 < x < %s$).\\\\ \n"
        "Bảng biến thiên của hàm số $f(x)$ trên $[0; %s]$:\n"
        "\\begin{center}\n"
        "\\begin{tikzpicture}\n"
        "\\tkzTabInit[espcl=3.2,lgt=1.5]\n"
        "{$x$/1,$f'(x)$/0.8,$f(x)$/2.2}\n"
        "{$0$,$%s$,$%s$}\n"
        "\\tkzTabLine{,-,0,+,}\n"
        "\\tkzTabVar{+/$%s$,-/$%s$,+/$%s$}\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
        "Từ bảng biến thiên ta thấy hàm số $f(x)$ đạt giá trị nhỏ nhất tại $x = %s$ và giá trị nhỏ nhất bằng $%s \\approx %s\\text{ (km)}$.\\\\ \n"
        "Vậy tổng độ dài đường ống dẫn nước nhỏ nhất bằng $%s\\text{ km}$."
    ) % (
        AB, a,
        h, h, h,
        a2,
        h, a2, h,
        h, a2, h,
        a2, a2, a2,
        a2, a2, x0_tex, h,
        h,
        x0_tex, h,
        f0_val, fmin_tex, fh_tex,
        x0_tex, fmin_tex, kq_str,
        kq_str,
    )

    dapan = ' \\shortans[0]{$%s$} ' % kq_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

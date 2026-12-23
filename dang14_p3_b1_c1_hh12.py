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


def bt_dang14_p3_b1_c1_hh12(self):
    # Random các cạnh nguyên (a=AB, b=AD, c=AA') với góc A'AB = A'AD = 60 độ sao cho đường chéo AC' là số nguyên đẹp
    valid_configs = []
    for a in range(1, 13):
        for b in range(a + 1, 13):
            for c in range(2, 13):
                s = a * a + b * b + c * c + a * c + b * c
                r = math.isqrt(s)
                if r * r == s:
                    valid_configs.append((a, b, c, r))
                    valid_configs.append((b, a, c, r))

    a, b, c, ans = random.choice(valid_configs)

    dot_AB_AA1 = Fraction(a * c, 2)
    dot_AD_AA1 = Fraction(b * c, 2)
    if dot_AB_AA1.denominator == 1:
        s_AB_AA1 = str(dot_AB_AA1.numerator)
    else:
        s_AB_AA1 = ('%s' % float(dot_AB_AA1)).rstrip('0').rstrip('.').replace('.', ',')

    if dot_AD_AA1.denominator == 1:
        s_AD_AA1 = str(dot_AD_AA1.numerator)
    else:
        s_AD_AA1 = ('%s' % float(dot_AD_AA1)).rstrip('0').rstrip('.').replace('.', ',')

    a2 = a * a
    b2 = b * b
    c2 = c * c
    AC1_sq = ans * ans
    sum_dots_2 = a * c + b * c

    # Hình vẽ TikZ cố định tọa độ điểm, màu black, nét dày 1pt, giữ đúng hình dạng hình hộp
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (3.5,0);\n'
        '\\coordinate (A) at (1.2,1.1);\n'
        '\\coordinate (D) at (4.7,1.1);\n'
        '\\coordinate (Bp) at (0.65,1.95);\n'
        '\\coordinate (Cp) at (4.15,1.95);\n'
        '\\coordinate (Ap) at (1.85,3.05);\n'
        '\\coordinate (Dp) at (5.35,3.05);\n'
        '\\draw[line width=1pt, dashed] (B)--(A)--(D);\n'
        '\\draw[line width=1pt, dashed] (A)--(Ap);\n'
        '\\draw[line width=1pt, dashed] (A)--(Cp);\n'
        '\\draw[line width=1pt] (B)--(C)--(D)--(Dp)--(Ap)--(Bp)--(B);\n'
        '\\draw[line width=1pt] (Bp)--(Cp)--(Dp);\n'
        '\\draw[line width=1pt] (C)--(Cp);\n'
        '\\draw[line width=0.8pt] (0.98,0.90)--(1.28,0.90)--(1.50,1.10);\n'
        '\\draw[line width=0.8pt] (1.62,1.10) arc (0:71.6:0.42);\n'
        '\\draw[line width=0.8pt] (1.364,1.593) arc (71.6:222.5:0.52);\n'
        '\\fill (B) circle (1pt) node[below left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (A) circle (1pt) node[below=6pt] {$A$};\n'
        '\\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\fill (Bp) circle (1pt) node[left] {$B\'$};\n'
        '\\fill (Cp) circle (1pt) node[below right] {$C\'$};\n'
        '\\fill (Ap) circle (1pt) node[above] {$A\'$};\n'
        '\\fill (Dp) circle (1pt) node[above right] {$D\'$};\n'
        '\\node[below] at (1.75,0) {$%s$};\n'
        '\\node[below right] at (4.10,0.55) {$%s$};\n'
        '\\node[right] at (5.02,2.08) {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (b, a, c)
    )

    noidungcauhoi = (
        'Cho hình hộp $ABCD.A\'B\'C\'D\'$ có đáy $ABCD$ là hình chữ nhật với $AB = %s$, $AD = %s$ (hình vẽ bên). '
        'Cạnh bên $AA\' = %s$ và $\\widehat{A\'AB} = \\widehat{A\'AD} = 60^\\circ$. '
        'Độ dài đường chéo $AC\'$ của hình hộp đã cho bằng bao nhiêu?\n'
        '%s\n'
        % (a, b, c, hinh_ve)
    )

    loigiai = (
        'Theo quy tắc hình hộp, ta có $\\overrightarrow{AC\'} = \\overrightarrow{AB} + \\overrightarrow{AD} + \\overrightarrow{AA\'}$.\\\\\n'
        'Suy ra:\n'
        '$$AC\'^2 = \\left(\\overrightarrow{AB} + \\overrightarrow{AD} + \\overrightarrow{AA\'}\\right)^2 '
        '= AB^2 + AD^2 + AA\'^2 + 2\\left(\\overrightarrow{AB} \\cdot \\overrightarrow{AD} + \\overrightarrow{AB} \\cdot \\overrightarrow{AA\'} + \\overrightarrow{AD} \\cdot \\overrightarrow{AA\'}\\right).$$\n'
        'Vì $ABCD$ là hình chữ nhật nên $AB \\perp AD \\Rightarrow \\overrightarrow{AB} \\cdot \\overrightarrow{AD} = 0$.\\\\\n'
        'Mặt khác:\\\\\n'
        '- $\\overrightarrow{AB} \\cdot \\overrightarrow{AA\'} = AB \\cdot AA\' \\cdot \\cos\\widehat{A\'AB} = %s \\cdot %s \\cdot \\cos 60^\\circ = %s$.\\\\\n'
        '- $\\overrightarrow{AD} \\cdot \\overrightarrow{AA\'} = AD \\cdot AA\' \\cdot \\cos\\widehat{A\'AD} = %s \\cdot %s \\cdot \\cos 60^\\circ = %s$.\\\\\n'
        'Do đó:\n'
        '$$AC\'^2 = %s^2 + %s^2 + %s^2 + 2(0 + %s + %s) = %s + %s + %s + %s = %s.$$\n'
        'Vậy $AC\' = \\sqrt{%s} = %s$.'
    ) % (
        a, c, s_AB_AA1,
        b, c, s_AD_AA1,
        a, b, c, s_AB_AA1, s_AD_AA1, a2, b2, c2, sum_dots_2, AC1_sq,
        AC1_sq, ans
    )

    dapan = ' \\shortans[0]{$%s$} ' % ans

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

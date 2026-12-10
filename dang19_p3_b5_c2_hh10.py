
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


def bt_dang19_p3_b5_c2_hh10(self):
    def fmt_shift(var, val):
        if val > 0:
            return '%s - %d' % (var, val)
        return '%s + %d' % (var, -val)
    def fmt_term1(c, s):
        if c == 1:
            return '(%s)' % s
        if c == -1:
            return '-(%s)' % s
        return '%d(%s)' % (c, s)
    def fmt_term2(c, s):
        if c == 1:
            return '+ (%s)' % s
        if c == -1:
            return '- (%s)' % s
        if c > 0:
            return '+ %d(%s)' % (c, s)
        return '- %d(%s)' % (-c, s)
    def fmt_mul(r, expr):
        if r == 1:
            return expr
        if r == -1:
            return '-%s' % expr
        return '%s%s' % (latex(r), expr)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        x0 = random.choice([i for i in range(-8, 9) if i != 0])
        y0 = random.choice([i for i in range(-8, 9) if i != 0])
        sa = fmt_shift('a', x0)
        sb = fmt_shift('b', y0)
        eq_dot = '%s %s = 0' % (fmt_term1(-x0, sa), fmt_term2(-y0, sb))
        k_ratio = Rational(-x0, y0)
        k_sq = Rational(x0 * x0, y0 * y0)
        coef_s = Rational(abs(x0), 2 * abs(y0))
        min_s = Rational(abs(x0 * y0), 2)
        kq = x0 * x0 + y0 * y0
        b_expr = fmt_mul(k_ratio, '(%s)' % sa)
        ksq_expr = fmt_mul(k_sq, '(%s)^2' % sa)
        if coef_s == 1:
            s_tail = '(%s)^2 + %d \\ge %s' % (sa, y0 * y0, latex(min_s))
        else:
            s_tail = '%s\\left[(%s)^2 + %d\\right] = %s(%s)^2 + %s \\ge %s' % (latex(coef_s), sa, y0 * y0, latex(coef_s), sa, latex(min_s), latex(min_s))
        noidungcauhoi = (
            'Trong mặt phẳng tọa độ $Oxy$ cho điểm $M(%d;%d)$. Giả sử $A(a;0)$ và $B(0;b)$ là hai điểm sao cho tam giác $MAB$ vuông tại $M$ và có diện tích nhỏ nhất. Giá trị của biểu thức $T=a^2+b^2$ bằng bao nhiêu?'
        ) % (x0, y0)
        loigiai = (
            'Ta có $\\overrightarrow{MA}=(%s;%d)$, $\\overrightarrow{MB}=(%d;%s)$. \\\\ '
            'Tam giác $MAB$ là tam giác vuông tại $M$ khi và chỉ khi \\\\ '
            '$\\overrightarrow{MA}\\cdot\\overrightarrow{MB}=0 \\Leftrightarrow %s \\Leftrightarrow %s=%s$. \\\\ '
            '$S_{MAB}=\\dfrac{1}{2}MA\\cdot MB=\\dfrac{1}{2}\\sqrt{(%s)^2+%d}\\cdot\\sqrt{%d+(%s)^2}=\\dfrac{1}{2}\\sqrt{(%s)^2+%d}\\cdot\\sqrt{%d+%s}=%s$. \\\\ '
            'Do đó $\\min S_{MAB}=%s$ đạt được khi $a=%d$, khi đó $b=%d$. Vậy $T=a^2+b^2=%d$.'
        ) % (
            sa, -y0, -x0, sb,
            eq_dot, sb, b_expr,
            sa, y0 * y0, x0 * x0, sb, sa, y0 * y0, x0 * x0, ksq_expr, s_tail,
            latex(min_s), x0, y0, kq
        )
        loigiai = loigiai.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
        dapan = '\\shortans[0]{$%s$}\n' % (latex(kq))
    content = ('\\begin{minipage}{\\textwidth} \n'
    '\\begin{ex}\n'+ str(noidungcauhoi)+str(dapan)+
    '\\loigiai{ \n' +str(loigiai)+'}\n'
    '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac','\\dfrac')
    return content

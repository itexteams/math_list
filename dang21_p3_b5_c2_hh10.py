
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


def bt_dang21_p3_b5_c2_hh10(self):
    def fix_signs(s):
        return s.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
    def fmt_dec_dot(val, digits):
        q = Decimal('1') if digits == 0 else Decimal('0.' + '0' * (digits - 1) + '1')
        d = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
        s = ('{0:.' + str(digits) + 'f}').format(d)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s
    lisdang = ['1', '2', '3', '4']
    dang = random.choice(lisdang)
    u_int = random.choice([i for i in range(11, 30) if i % 10 != 0])
    u_val = u_int / 10.0
    u_vn = fmt_dec_dot(u_val, 1).replace('.', ',')
    if dang == '1':
        ten_pt, ct_pt, nt_tam, nt_ngoai, ten_goc, goc = 'sulfur dioxide', r'\text{SO}_2', 'S', 'O', 'OSO', 120
        mu_val = u_val
        kq_dot = fmt_dec_dot(mu_val, 1)
        yeu_cau_tron = ''
    elif dang == '2':
        ten_pt, ct_pt, nt_tam, nt_ngoai, ten_goc, goc = 'sulfur dioxide', r'\text{SO}_2', 'S', 'O', 'OSO', 119
        mu2_val = 2 * (u_val ** 2) * (1 + math.cos(math.radians(goc)))
        mu_val = math.sqrt(mu2_val)
        kq_dot = fmt_dec_dot(mu_val, 2)
        yeu_cau_tron = ' (làm tròn kết quả đến hàng phần trăm)'
    elif dang == '3':
        ten_pt, ct_pt, nt_tam, nt_ngoai, ten_goc, goc = 'nitrogen dioxide', r'\text{NO}_2', 'N', 'O', 'ONO', 134
        mu2_val = 2 * (u_val ** 2) * (1 + math.cos(math.radians(goc)))
        mu_val = math.sqrt(mu2_val)
        kq_dot = fmt_dec_dot(mu_val, 2)
        yeu_cau_tron = ' (làm tròn kết quả đến hàng phần trăm)'
    else:
        ten_pt, ct_pt, nt_tam, nt_ngoai, ten_goc, goc = 'oxygen difluoride', r'\text{OF}_2', 'O', 'F', 'FOF', 103
        mu2_val = 2 * (u_val ** 2) * (1 + math.cos(math.radians(goc)))
        mu_val = math.sqrt(mu2_val)
        kq_dot = fmt_dec_dot(mu_val, 2)
        yeu_cau_tron = ' (làm tròn kết quả đến hàng phần trăm)'
    kq = Decimal(kq_dot)
    kq_vn = kq_dot.replace('.', ',')
    R = 2.6
    rad = math.radians(goc / 2.0)
    ox = round(R * math.sin(rad), 2)
    oy = round(-R * math.cos(rad), 2)
    my = round(-2 * R * math.cos(rad), 2)
    nx = round(0.09 * math.cos(rad), 2)
    ny = round(0.09 * math.sin(rad), 2)
    tikz_code = (
        r'\begin{center}' + '\n'
        r'\begin{tikzpicture}[line width=1pt, >=stealth, scale=1]' + '\n'
        r'\coordinate (S) at (0,0);' + '\n'
        + r'\coordinate (O1) at (%s,%s);' % (-ox, oy) + '\n'
        + r'\coordinate (O2) at (%s,%s);' % (ox, oy) + '\n'
        + r'\coordinate (M) at (0,%s);' % (my) + '\n'
        + r'\filldraw[fill=gray!25, draw=gray!70] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s) -- cycle;' % (nx, -ny, round(-ox + nx, 2), round(oy - ny, 2), round(-ox - nx, 2), round(oy + ny, 2), -nx, ny) + '\n'
        + r'\filldraw[fill=gray!25, draw=gray!70] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s) -- cycle;' % (nx, ny, round(ox + nx, 2), round(oy + ny, 2), round(ox - nx, 2), round(oy - ny, 2), -nx, -ny) + '\n'
        + r'\shade[ball color=yellow!80!olive] (S) circle (0.38);' + '\n'
        + r'\shade[ball color=red!80!black] (O1) circle (0.36);' + '\n'
        + r'\shade[ball color=red!80!black] (O2) circle (0.36);' + '\n'
        + r'\draw[dashed, cyan!70!black] (O1) -- (M) -- (O2);' + '\n'
        + r'\draw[->, cyan!80!blue] (S) -- (O1) node[midway, above left=3pt] {$\overrightarrow{\mu_1}$};' + '\n'
        + r'\draw[->, cyan!80!blue] (S) -- (O2) node[midway, above right=3pt] {$\overrightarrow{\mu_2}$};' + '\n'
        + r'\draw[->, orange!90!black] (S) -- (M) node[midway, right=2pt] {$\vec{\mu}$};' + '\n'
        + r'\node[font=\bfseries] at (0.14,0.16) {%s};' % (nt_tam) + '\n'
        + r'\node[white, font=\bfseries] at (%s,%s) {%s};' % (round(-ox - 0.14, 2), round(oy + 0.12, 2), nt_ngoai) + '\n'
        + r'\node[white, font=\bfseries] at (%s,%s) {%s};' % (round(ox + 0.14, 2), round(oy + 0.12, 2), nt_ngoai) + '\n'
        + r'\end{tikzpicture}' + '\n'
        + r'\end{center}'
    )
    noidungcauhoi_text = fix_signs(
        r'Phân tử %s ($%s$) có cấu tạo hình chữ V, góc liên kết $\widehat{%s}$ gần bằng $%s^\circ$. Người ta biểu diễn sự phân cực giữa nguyên tử %s với mỗi nguyên tử %s bằng các vectơ $\overrightarrow{\mu_1}$ và $\overrightarrow{\mu_2}$, có cùng phương với liên kết cộng hoá trị, có chiều từ nguyên tử %s về mỗi nguyên tử %s và cùng có độ dài là $%s$ đơn vị (như hình vẽ). Cho biết vectơ tổng $\vec{\mu} = \overrightarrow{\mu_1} + \overrightarrow{\mu_2}$ được dùng để biểu diễn sự phân cực của cả phân tử $%s$. Độ dài của $\vec{\mu}$%s bằng bao nhiêu?' % (ten_pt, ct_pt, ten_goc, goc, nt_tam, nt_ngoai, nt_tam, nt_ngoai, u_vn, ct_pt, yeu_cau_tron)
    )
    noidungcauhoi = noidungcauhoi_text + '\n' + tikz_code + '\n'
    if goc == 120:
        loigiai = fix_signs(
            r'''Ta có $\left(\overrightarrow{\mu_1}, \overrightarrow{\mu_2}\right) = 120^\circ$ và $\left|\overrightarrow{\mu_1}\right| = \left|\overrightarrow{\mu_2}\right| = %s$.\\
    Suy ra $\left|\vec{\mu}\right|^2 = \left(\overrightarrow{\mu_1} + \overrightarrow{\mu_2}\right)^2 = \left|\overrightarrow{\mu_1}\right|^2 + \left|\overrightarrow{\mu_2}\right|^2 + 2\left|\overrightarrow{\mu_1}\right|\left|\overrightarrow{\mu_2}\right|\cos\left(\overrightarrow{\mu_1}, \overrightarrow{\mu_2}\right)$\\
    $= %s^2 + %s^2 + 2 \cdot %s \cdot %s \cdot \cos 120^\circ = %s^2$.\\
    Do đó $\left|\vec{\mu}\right| = %s$.\\
    Vậy độ dài của $\vec{\mu}$ là $%s$ đơn vị.''' % (u_vn, u_vn, u_vn, u_vn, u_vn, u_vn, kq_vn, kq_vn)
        )
    else:
        mu2_vn = fmt_dec_dot(mu2_val, 4).replace('.', ',')
        loigiai = fix_signs(
            r'''Ta có $\left(\overrightarrow{\mu_1}, \overrightarrow{\mu_2}\right) = %s^\circ$ và $\left|\overrightarrow{\mu_1}\right| = \left|\overrightarrow{\mu_2}\right| = %s$.\\
    Suy ra $\left|\vec{\mu}\right|^2 = \left(\overrightarrow{\mu_1} + \overrightarrow{\mu_2}\right)^2 = \left|\overrightarrow{\mu_1}\right|^2 + \left|\overrightarrow{\mu_2}\right|^2 + 2\left|\overrightarrow{\mu_1}\right|\left|\overrightarrow{\mu_2}\right|\cos\left(\overrightarrow{\mu_1}, \overrightarrow{\mu_2}\right)$\\
    $= %s^2 + %s^2 + 2 \cdot %s \cdot %s \cdot \cos %s^\circ \approx %s$.\\
    Do đó $\left|\vec{\mu}\right| \approx %s$.\\
    Vậy độ dài của $\vec{\mu}$ gần bằng $%s$ đơn vị.''' % (goc, u_vn, u_vn, u_vn, u_vn, u_vn, goc, mu2_vn, kq_vn, kq_vn)
        )
    dapan=('\\shortans[0]{$%s$}\n'%(latex(kq))).replace('.', ',')
    content = ('\\begin{minipage}{\\textwidth} \n' '\\begin{ex}\n'+ str(noidungcauhoi)+str(dapan)+ '\\loigiai{ \n' +str(loigiai)+'}\n' '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac','\\dfrac')
    return content

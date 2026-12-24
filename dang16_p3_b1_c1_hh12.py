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


def bt_dang16_p3_b1_c1_hh12(self):
    def fmt_fr_vi(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        s = ('%s' % float(fr)).rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Danh sách cặp vectơ cạnh trong tứ diện đều ABCD (cặp góc 60 độ hoặc 120 độ)
    pairs_60 = [
        ('AB', 'AC', 'BAC', 60),
        ('AB', 'AD', 'BAD', 60),
        ('AC', 'AD', 'CAD', 60),
        ('BA', 'BC', 'ABC', 60),
        ('BA', 'BD', 'ABD', 60),
        ('CA', 'CB', 'ACB', 60),
        ('CA', 'CD', 'ACD', 60),
        ('DA', 'DB', 'ADB', 60),
        ('DA', 'DC', 'ADC', 60),
        ('BC', 'BD', 'CBD', 60),
    ]
    pairs_120 = [
        ('AB', 'CA', 'BAC', 120),
        ('AB', 'DA', 'BAD', 120),
        ('AC', 'BA', 'CAB', 120),
        ('BC', 'AB', 'ABC', 120),
        ('CD', 'AC', 'ACD', 120),
    ]

    while True:
        a = random.choice([1, 1, 2, 3, 4, 5, 6, 7, 8, 9])
        if random.choice([True, True, False]):
            u_name, v_name, tri_ang, deg = random.choice(pairs_60)
            dot_fr = Fraction(a * a, 2)
        else:
            u_name, v_name, tri_ang, deg = random.choice(pairs_120)
            dot_fr = Fraction(-a * a, 2)
        ans_s = fmt_fr_vi(dot_fr)
        if len(ans_s) <= 4:
            break

    # Hình vẽ TikZ cố định tọa độ điểm, màu black, nét dày 1pt, giữ đúng 100% hình dạng tứ diện ABCD trong ảnh
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (D) at (3.4,0);\n'
        '\\coordinate (C) at (1.2,-0.85);\n'
        '\\coordinate (A) at (1.2,2.05);\n'
        '\\draw[line width=1pt, dashed] (B)--(D);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(A) (A)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (D) circle (1pt) node[right] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tứ diện đều $ABCD$ có cạnh bằng $%s$. Tích vô hướng của hai vectơ $\\overrightarrow{%s}$ và $\\overrightarrow{%s}$ có giá trị bằng bao nhiêu?\n'
        '%s\n'
        % (a, u_name, v_name, hinh_ve)
    )

    if deg == 60:
        angle_explain = (
            'Vì $ABCD$ là tứ diện đều cạnh bằng $%s$ nên các mặt là tam giác đều cạnh $%s$, suy ra $\\left(\\overrightarrow{%s}, \\overrightarrow{%s}\\right) = \\widehat{%s} = 60^\\circ$.\\\\\n'
            % (a, a, u_name, v_name, tri_ang)
        )
    else:
        angle_explain = (
            'Vì $ABCD$ là tứ diện đều cạnh bằng $%s$ nên các mặt là tam giác đều cạnh $%s$, suy ra $\\widehat{%s} = 60^\\circ$ '
            'nên góc giữa hai vectơ $\\left(\\overrightarrow{%s}, \\overrightarrow{%s}\\right) = 180^\\circ - 60^\\circ = 120^\\circ$.\\\\\n'
            % (a, a, tri_ang, u_name, v_name)
        )

    loigiai = (
        '%s'
        'Do đó:\n'
        '$$\\overrightarrow{%s} \\cdot \\overrightarrow{%s} = %s \\cdot %s \\cdot \\cos %s^\\circ = %s.$$'
        % (angle_explain, u_name, v_name, a, a, deg, ans_s)
    )

    dapan = ' \\shortans[0]{$%s$} ' % ans_s

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

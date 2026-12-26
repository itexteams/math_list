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


def bt_dang28_p1_b4_c1_ds12(self):
    vals = [1, 2, 3, 4, 5]
    x_tcd = random.choice(vals)
    y_tcn = random.choice([v for v in vals if v != x_tcd])
    dang = random.choice(['1', '2', '3', '4'])

    hinhve = (
        '\n\\begin{center}\n'
        '\\scalebox{0.85}{\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\draw[line width=0.8pt] (-2.3,0) -- (5.5,0);\n'
        '\\draw[line width=0.8pt] (0,-2.6) -- (0,4.3);\n'
        '\\draw[line width=0.8pt] (2,-2.6) -- (2,4.2);\n'
        '\\draw[line width=0.8pt] (-2.2,1) -- (5.2,1);\n'
        '\\draw[line width=1.2pt, samples=100, smooth, domain=-2.2:1.71] plot (\\x, {1 + 1/(\\x - 2)});\n'
        '\\draw[line width=1.2pt, samples=100, smooth, domain=2.31:5.4] plot (\\x, {1 + 1/(\\x - 2)});\n'
        '\\node[below right] at (0,0) {$O$};\n'
        '\\node[above right] at (0,1) {$%s$};\n'
        '\\node[below right] at (2,0) {$%s$};\n'
        '\\node[below left] at (5.3,0) {$x$};\n'
        '\\node[right] at (0,4.0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '}\n'
        '\\end{center}\n'
    ) % (y_tcn, x_tcd)

    noidungcauhoi = (
        'Cho hàm số $y = \\dfrac{ax+b}{cx+d}$ (với $a, b, c, d \\in \\mathbb{R}$, $c \\ne 0$ và $ad - bc \\ne 0$), '
        'có đồ thị $(C)$ như hình bên:%s'
        'Khẳng định nào sau đây là đúng? \n'
    ) % (hinhve)

    if dang == '1':
        da_d = '\\True Phương trình đường tiệm cận ngang của đồ thị $(C)$ là $y = %s$' % (y_tcn)
        da_s1 = 'Phương trình đường tiệm cận đứng của đồ thị $(C)$ là $x = %s$' % (y_tcn)
        da_s2 = 'Đồ thị $(C)$ không có điểm chung với trục hoành'
        da_s3 = 'Đồ thị $(C)$ không có điểm chung với trục tung'
        kl_dung = 'Phương trình đường tiệm cận ngang của đồ thị $(C)$ là $y = %s$' % (y_tcn)
    elif dang == '2':
        da_d = '\\True Phương trình đường tiệm cận đứng của đồ thị $(C)$ là $x = %s$' % (x_tcd)
        da_s1 = 'Phương trình đường tiệm cận ngang của đồ thị $(C)$ là $y = %s$' % (x_tcd)
        da_s2 = 'Đồ thị $(C)$ không có điểm chung với trục hoành'
        da_s3 = 'Đồ thị $(C)$ không có điểm chung với trục tung'
        kl_dung = 'Phương trình đường tiệm cận đứng của đồ thị $(C)$ là $x = %s$' % (x_tcd)
    elif dang == '3':
        da_d = '\\True Đồ thị $(C)$ có một điểm chung với trục hoành'
        da_s1 = 'Phương trình đường tiệm cận ngang của đồ thị $(C)$ là $y = %s$' % (x_tcd)
        da_s2 = 'Phương trình đường tiệm cận đứng của đồ thị $(C)$ là $x = %s$' % (y_tcn)
        da_s3 = 'Đồ thị $(C)$ không có điểm chung với trục tung'
        kl_dung = 'Đồ thị $(C)$ có một điểm chung với trục hoành'
    else:
        da_d = '\\True Đồ thị $(C)$ có một điểm chung với trục tung'
        da_s1 = 'Phương trình đường tiệm cận ngang của đồ thị $(C)$ là $y = %s$' % (x_tcd)
        da_s2 = 'Phương trình đường tiệm cận đứng của đồ thị $(C)$ là $x = %s$' % (y_tcn)
        da_s3 = 'Đồ thị $(C)$ không có điểm chung với trục hoành'
        kl_dung = 'Đồ thị $(C)$ có một điểm chung với trục tung'

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    loigiai = (
        'Dựa vào đồ thị $(C)$ của hàm số $y = \\dfrac{ax+b}{cx+d}$, ta có:\\\\\n'
        'Đường tiệm cận đứng của đồ thị $(C)$ là $x = %s$ và đường tiệm cận ngang của đồ thị $(C)$ là $y = %s$.\\\\\n'
        'Đồ thị $(C)$ cắt trục hoành tại một điểm (có hoành độ thuộc $(0; %s)$) và cắt trục tung tại một điểm (có tung độ thuộc $(0; %s)$).\\\\\n'
        'Vậy khẳng định đúng là: "%s".'
    ) % (x_tcd, y_tcn, x_tcd, y_tcn, kl_dung)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choice \n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '{' + str(list_1[0]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')

    return content

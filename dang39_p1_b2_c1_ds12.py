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


def bt_dang39_p1_b2_c1_ds12(self):
    # Random nhãn hoành độ đoạn [-k; 2k] và tung độ cực tiểu m < 0, cực đại M > k > 0
    k = random.choice([1, 2])
    m_val = random.choice([-3, -2, -1])
    M_val = random.choice([v for v in [2, 3, 4, 5] if v > k])

    # Giữ cố định tọa độ hình vẽ TikZ đúng 100% hình dạng mẫu
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (-1,0);\n'
        '\\coordinate (B) at (2,0);\n'
        '\\coordinate (C) at (0,3);\n'
        '\\coordinate (D) at (0,-1);\n'
        '\\coordinate (P) at (-1,3);\n'
        '\\coordinate (Q) at (2,3);\n'
        '\\draw[line width=1pt, ->] (-1.8,0)--(3.6,0) node[above] {$x$};\n'
        '\\draw[line width=1pt, ->] (0,-2.1)--(0,4.2) node[right] {$y$};\n'
        '\\draw[line width=1pt, dashed] (A)--(P)--(Q)--(B);\n'
        '\\draw[line width=1pt, smooth, samples=200, domain=-1.1:3.1] plot (\\x,{-(\\x)^3+3*(\\x)^2-1});\n'
        '\\fill (O) circle (1pt) node[above right] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$-%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (C) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (D) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (P) circle (1pt);\n'
        '\\fill (Q) circle (1pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(k), str(2 * k), str(M_val), str(m_val))
    )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hàm số $y=f(x)$ có đồ thị như hình vẽ. Trên đoạn $[-%s;%s]$, hàm số đã cho đạt giá trị nhỏ nhất tại\n'
        '%s\n'
        % (str(k), str(2 * k), hinh_ve)
    )

    # Các phương án (không có dấu chấm ở cuối, luôn phân biệt: -k < 0 < k < M)
    da_d = '\\True $x=0$'
    da_s1 = '$x=%s$' % str(k)
    da_s2 = '$x=%s$' % str(M_val)
    da_s3 = '$x=-%s$' % str(k)

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Dựa vào đồ thị hàm số $y=f(x)$ trên đoạn $[-%s;%s]$, ta thấy:\\\\\n'
        '- Hàm số nghịch biến trên khoảng $(-%s;0)$ và đồng biến trên khoảng $(0;%s)$.\\\\\n'
        '- Giá trị lớn nhất của hàm số trên đoạn $[-%s;%s]$ bằng $%s$ (đạt được tại $x=-%s$ và $x=%s$).\\\\\n'
        '- Giá trị nhỏ nhất của hàm số trên đoạn $[-%s;%s]$ bằng $%s$ và đạt được duy nhất tại $x=0$.\\\\\n'
        'Vậy trên đoạn $[-%s;%s]$, hàm số đã cho đạt giá trị nhỏ nhất tại $x=0$.'
        % (
            str(k), str(2 * k),
            str(k), str(2 * k),
            str(k), str(2 * k), str(M_val), str(k), str(2 * k),
            str(k), str(2 * k), str(m_val),
            str(k), str(2 * k),
        )
    )

    # Xuất câu trắc nghiệm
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

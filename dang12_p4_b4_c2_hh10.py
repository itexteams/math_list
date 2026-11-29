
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


def bt_dang12_p4_b4_c2_hh10(self):
    def fix_sign(s):
        return s.replace(' ', ' ')
    lisdang=['1']
    dang=random.choice(lisdang)
    if dang=='1':
        xa = random.choice([-3, -2, 2, 3])
        ya = random.choice([-3, -2, -1, 1, 2, 3])
        if xa > 0:
            x1a = -xa - 1
            pos_ya_label = "left"
            pos_a_label = "above left" if ya > 0 else "below left"
        else:
            x1a = -xa + 1
            pos_ya_label = "right"
            pos_a_label = "above right" if ya > 0 else "below right"
        y1a = 0
        x2a = x1a + xa
        y2a = y1a + ya
        pos_xa_label = "below" if ya > 0 else "above"
        pos_o_label = "below left" if ya > 0 else "above left"
        kieu_b = random.choice(['ngang', 'doc', 'xien'])
        if kieu_b == 'ngang':
            xb = random.choice([-4, -3, -2, 2, 3, 4])
            yb = 0
            x1b = -xb // 2 - 1 if xb > 0 else -xb // 2 + 1
            y1b = -2 if ya > 0 else 2
            x2b = x1b + xb
            y2b = y1b
            pos_b_label = "above" if ya > 0 else "below"
        elif kieu_b == 'doc':
            xb = 0
            yb = random.choice([-3, -2, 2, 3])
            x1b = random.choice([-3, -2, 2, 3])
            if ya > 0:
                y1b = -1 if yb < 0 else -1 - yb
            else:
                y1b = 1 if yb > 0 else 1 - yb
            x2b = x1b
            y2b = y1b + yb
            pos_b_label = "left" if x1b < 0 else "right"
        else:
            xb = random.choice([-3, -2, 2, 3])
            yb = random.choice([-2, -1, 1, 2])
            x1b = -xb // 2 - 1 if xb > 0 else -xb // 2 + 1
            if ya > 0:
                y1b = -1 if yb < 0 else -1 - yb
            else:
                y1b = 1 if yb > 0 else 1 - yb
            x2b = x1b + xb
            y2b = y1b + yb
            pos_b_label = "above left" if xb * yb > 0 else "above right"
        xmin = min(-4, x1a - 1, x2a - 1, x1b - 1, x2b - 1, xa - 1)
        xmax = max(5, x1a + 1, x2a + 1, x1b + 1, x2b + 1, xa + 1)
        ymin = min(-4, y1a - 1, y2a - 1, y1b - 1, y2b - 1, ya - 1)
        ymax = max(4, y1a + 1, y2a + 1, y1b + 1, y2b + 1, ya + 1)
        hinh_de = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[line width=1pt, >=stealth, scale=0.65]\n"
            f"\\draw[step=1cm, gray, line width=0.4pt, dotted] ({xmin},{ymin}) grid ({xmax},{ymax});\n"
            f"\\draw[->] ({xmin},0) -- ({xmax},0) node[below left] {{$x$}};\n"
            f"\\draw[->] (0,{ymin}) -- (0,{ymax}) node[below left] {{$y$}};\n"
            f"\\fill (0,0) circle (2pt) node[{pos_o_label}] {{$O$}};\n"
            f"\\fill (1,0) circle (2pt) node[{pos_xa_label}] {{$1$}};\n"
            f"\\draw[->] ({x1a},{y1a}) -- ({x2a},{y2a}) node[midway, {pos_a_label}] {{$\\vec{{a}}$}};\n"
            f"\\draw[->] ({x1b},{y1b}) -- ({x2b},{y2b}) node[midway, {pos_b_label}] {{$\\vec{{b}}$}};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        hinh_lg = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[line width=1pt, >=stealth, scale=0.65]\n"
            f"\\draw[step=1cm, gray, line width=0.4pt, dotted] ({xmin},{ymin}) grid ({xmax},{ymax});\n"
            f"\\draw[->] ({xmin},0) -- ({xmax},0) node[below left] {{$x$}};\n"
            f"\\draw[->] (0,{ymin}) -- (0,{ymax}) node[below left] {{$y$}};\n"
            f"\\fill (0,0) circle (2pt) node[{pos_o_label}] {{$O$}};\n"
            f"\\fill (1,0) circle (2pt) node[{pos_xa_label}] {{$1$}};\n"
            f"\\fill ({xa},0) circle (2pt) node[{pos_xa_label}] {{${xa}$}};\n"
            f"\\fill (0,{ya}) circle (2pt) node[{pos_ya_label}] {{${ya}$}};\n"
            f"\\fill ({xa},{ya}) circle (2pt);\n"
            f"\\draw[->] ({x1a},{y1a}) -- ({x2a},{y2a}) node[midway, {pos_a_label}] {{$\\vec{{a}}$}};\n"
            f"\\draw[->] (0,0) -- ({xa},{ya});\n"
            f"\\draw[dashed] ({xa},0) -- ({xa},{ya}) -- (0,{ya});\n"
            f"\\draw[->] ({x1b},{y1b}) -- ({x2b},{y2b}) node[midway, {pos_b_label}] {{$\\vec{{b}}$}};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )
        noidungcauhoi = fix_sign(f"Trong mặt phẳng tọa độ $Oxy$. Tìm tọa độ các vectơ $\\vec{{a}}, \\vec{{b}}$ dưới hình vẽ.\n{hinh_de}")
        loigiai = fix_sign(f"{hinh_lg}\nTa có: $\\vec{{a}}=\\overrightarrow{{OA}}$ và $A({xa};{ya})$ nên $\\vec{{a}}=({xa};{ya})$ và tương tự $\\vec{{b}}=({xb};{yb})$.")
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+
        '\\loigiai{ \n'
        +str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content

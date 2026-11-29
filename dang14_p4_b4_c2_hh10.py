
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


def bt_dang14_p4_b4_c2_hh10(self):
    def fix_sign(s):
        return s.replace('+ -', '- ').replace('- -', '+ ').replace('+-', '-').replace('--', '+')
    def fmt_var_minus(var, val):
        if val == 0:
            return var
        if val > 0:
            return f"{var} - {val}"
        return f"{var} + {abs(val)}"
    def fmt_k_diff(k, var, val):
        if val == 0:
            return f"{k}{var}"
        inner = fmt_var_minus(var, val)
        return f"{k}({inner})"
    lisdang=['1']
    dang=random.choice(lisdang)
    if dang=='1':
        k = random.choice([2, 3, 4, 5])
        m = random.choice([-2, -1, 1, 2])
        xA = random.randint(-5, 5)
        yA = random.randint(-5, 5)
        while True:
            p = random.choice([-2, -1, 0, 1, 2])
            q = random.choice([-2, -1, 0, 1, 2])
            if p != 0 or q != 0:
                break
        xAB = k * p
        yAB = k * q
        xB = xA + xAB
        yB = yA + yAB
        xM = xA - m * p
        yM = yA - m * q
        if m == 1:
            eq_str = f"{k}\\overrightarrow{{AM}} + \\overrightarrow{{AB}} = \\vec{{0}}"
        elif m == -1:
            eq_str = f"{k}\\overrightarrow{{AM}} - \\overrightarrow{{AB}} = \\vec{{0}}"
        elif m > 1:
            eq_str = f"{k}\\overrightarrow{{AM}} + {m}\\overrightarrow{{AB}} = \\vec{{0}}"
        else:
            eq_str = f"{k}\\overrightarrow{{AM}} - {abs(m)}\\overrightarrow{{AB}} = \\vec{{0}}"
        am_x = fmt_var_minus("x_M", xA)
        am_y = fmt_var_minus("y_M", yA)
        cx = m * xAB
        cy = m * yAB
        term_x = f"+ {cx}" if cx >= 0 else f"- {abs(cx)}"
        term_y = f"+ {cy}" if cy >= 0 else f"- {abs(cy)}"
        lhs_x = f"{fmt_k_diff(k, 'x_M', xA)} {term_x}"
        lhs_y = f"{fmt_k_diff(k, 'y_M', yA)} {term_y}"
        noidungcauhoi = fix_sign(
            f"Trong mặt phẳng $Oxy$, cho các điểm $A({xA};{yA})$, $B({xB};{yB})$. Tìm tọa độ điểm $M$ thỏa ${eq_str}$?"
        )
        loigiai = fix_sign(
            f"Giả sử $M(x_M; y_M)$ suy ra $\\overrightarrow{{AM}} = ({am_x}; {am_y})$ và $\\overrightarrow{{AB}} = ({xAB}; {yAB})$. \\\\ \n"
            f"Ta có: ${eq_str} \\Leftrightarrow \\begin{{cases}} {lhs_x} = 0 \\\\ {lhs_y} = 0 \\end{{cases}} \\Leftrightarrow \\begin{{cases}} x_M = {xM} \\\\ y_M = {yM} \\end{{cases}} \\Rightarrow M({xM};{yM})$."
        )
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+
        '\\loigiai{ \n'
        +str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content

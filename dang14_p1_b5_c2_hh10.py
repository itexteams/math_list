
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


def bt_dang14_p1_b5_c2_hh10(self):
    lisdang = ['1', '2']
    dang = random.choice(lisdang)
    tri_list = [
        ('A', 'B', 'C', 'H'),
        ('M', 'N', 'P', 'K'),
        ('I', 'J', 'K', 'H'),
        ('D', 'E', 'F', 'I')
    ]
    P1, P2, P3, H = random.choice(tri_list)
    canh_chu = random.choice(['a', 'x'])
    k = random.choice([1, 2, 3])
    if k == 1:
        canh_str = canh_chu
        val_half = '\\frac{%s^2}{2}' % canh_chu
    elif k == 2:
        canh_str = '2%s' % canh_chu
        val_half = '2%s^2' % canh_chu
    else:
        canh_str = '3%s' % canh_chu
        val_half = '\\frac{9%s^2}{2}' % canh_chu
    v_1h = '\\overrightarrow{%s%s}' % (P1, H)
    v_h1 = '\\overrightarrow{%s%s}' % (H, P1)
    v_23 = '\\overrightarrow{%s%s}' % (P2, P3)
    v_12 = '\\overrightarrow{%s%s}' % (P1, P2)
    v_13 = '\\overrightarrow{%s%s}' % (P1, P3)
    v_32 = '\\overrightarrow{%s%s}' % (P3, P2)
    t_list = [
        '$%s \\cdot %s = 0$' % (v_1h, v_23),
        '$\\left(%s, %s\\right) = 150^\\circ$' % (v_12, v_h1),
        '$%s \\cdot %s = %s$' % (v_12, v_13, val_half),
        '$%s \\cdot %s = -%s$' % (v_13, v_32, val_half)
    ]
    f_list = [
        '$%s \\cdot %s = %s$' % (v_1h, v_23, val_half),
        '$\\left(%s, %s\\right) = 30^\\circ$' % (v_12, v_h1),
        '$%s \\cdot %s = -%s$' % (v_12, v_13, val_half),
        '$%s \\cdot %s = %s$' % (v_13, v_32, val_half)
    ]
    idx = random.choice([0, 1, 2, 3])
    if dang == '1':
        noidungcauhoi = 'Cho tam giác đều $%s%s%s$ có cạnh bằng $%s$ và chiều cao $%s%s$. Mệnh đề nào sau đây là sai?' % (P1, P2, P3, canh_str, P1, H)
        da = f_list[idx]
        s = [t_list[i] for i in range(4) if i != idx]
        ket_luan = 'Vậy mệnh đề sai là ' + da + '.'
    else:
        noidungcauhoi = 'Cho tam giác đều $%s%s%s$ có cạnh bằng $%s$ và chiều cao $%s%s$. Mệnh đề nào sau đây là đúng?' % (P1, P2, P3, canh_str, P1, H)
        da = t_list[idx]
        s = [f_list[i] for i in range(4) if i != idx]
        ket_luan = 'Vậy mệnh đề đúng là ' + da + '.'
    loigiai = ('''Ta có nhận xét sau:\\\\
    Vì $%s%s$ là đường cao của tam giác đều $%s%s%s$ nên $%s%s \\perp %s%s \\Rightarrow %s \\cdot %s = 0$.\\\\
    Tam giác đều $%s%s%s$ có đường cao $%s%s$ đồng thời là đường phân giác nên $\\widehat{%s%s%s} = 30^\\circ \\Rightarrow \\left(%s, %s\\right) = 30^\\circ$, suy ra $\\left(%s, %s\\right) = 180^\\circ - 30^\\circ = 150^\\circ$.\\\\
    Xác định được góc $\\left(%s, %s\\right)$ là góc $%s$ nên $\\left(%s, %s\\right) = 60^\\circ$, do đó $%s \\cdot %s = %s%s \\cdot %s%s \\cdot \\cos 60^\\circ = %s \\cdot %s \\cdot \\cos 60^\\circ = %s$.\\\\
    Xác định được góc $\\left(%s, %s\\right)$ là góc ngoài của góc $%s$ nên $\\left(%s, %s\\right) = 120^\\circ$, do đó $%s \\cdot %s = %s%s \\cdot %s%s \\cdot \\cos\\left(%s, %s\\right) = %s \\cdot %s \\cdot \\cos 120^\\circ = -%s$.\\\\
    %s''' % (
        P1, H, P1, P2, P3, P1, H, P2, P3, v_1h, v_23,
        P1, P2, P3, P1, H, P2, P1, H, v_12, v_1h, v_12, v_h1,
        v_12, v_13, P1, v_12, v_13, v_12, v_13, P1, P2, P1, P3, canh_str, canh_str, val_half,
        v_13, v_32, P3, v_13, v_32, v_13, v_32, P1, P3, P3, P2, v_13, v_32, canh_str, canh_str, val_half,
        ket_luan
    ))
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    da_d = ('\\True ' + str(da))
    da_s1 = str(das1)
    da_s2 = str(das2)
    da_s3 = str(das3)
    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+ 
        '\\choice \n'
        '{'+str(list_1[1])+'}\n'
        '{'+str(list_1[2])+'}\n'
        '{'+str(list_1[3])+'}\n'
        '{'+str(list_1[0])+'}\n'
        '\\loigiai{'+str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content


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


def bt_dang18_p1_b5_c2_hh10(self):
    lisdang = ['1', '2', '3']
    dang = random.choice(lisdang)
    tri_list = [
        ('A', 'B', 'C', 'a', 'b', 'c'),
        ('M', 'N', 'P', 'm', 'n', 'p'),
        ('D', 'E', 'F', 'd', 'e', 'f')
    ]
    P1, P2, P3, s1, s2, s3 = random.choice(tri_list)
    v_12 = '\\overrightarrow{%s%s}' % (P1, P2)
    v_21 = '\\overrightarrow{%s%s}' % (P2, P1)
    v_13 = '\\overrightarrow{%s%s}' % (P1, P3)
    v_31 = '\\overrightarrow{%s%s}' % (P3, P1)
    v_23 = '\\overrightarrow{%s%s}' % (P2, P3)
    v_32 = '\\overrightarrow{%s%s}' % (P3, P2)
    if dang == '1':
        expr_p = 'P = \\left(%s + %s\\right) \\cdot %s' % (v_12, v_13, v_23)
        da = '$P = %s^2 - %s^2$' % (s2, s3)
        s = [
            '$P = \\frac{%s^2 + %s^2}{2}$' % (s3, s2),
            '$P = \\frac{%s^2 + %s^2 + %s^2}{3}$' % (s3, s2, s1),
            '$P = \\frac{%s^2 + %s^2 - %s^2}{2}$' % (s3, s2, s1),
            '$P = %s^2 - %s^2$' % (s3, s2)
        ]
        loigiai = (
            'Ta có $P = \\left(%s + %s\\right) \\cdot %s = \\left(%s + %s\\right) \\cdot \\left(%s + %s\\right)$\\\\\n'
            '$= \\left(%s + %s\\right) \\cdot \\left(%s - %s\\right) = %s^2 - %s^2 = %s%s^2 - %s%s^2 = %s^2 - %s^2$.'
        ) % (
            v_12, v_13, v_23, v_12, v_13, v_21, v_13,
            v_13, v_12, v_13, v_12, v_13, v_12, P1, P3, P1, P2, s2, s3
        )
    elif dang == '2':
        expr_p = 'P = \\left(%s + %s\\right) \\cdot %s' % (v_21, v_23, v_13)
        da = '$P = %s^2 - %s^2$' % (s1, s3)
        s = [
            '$P = \\frac{%s^2 + %s^2}{2}$' % (s3, s1),
            '$P = \\frac{%s^2 + %s^2 + %s^2}{3}$' % (s3, s1, s2),
            '$P = \\frac{%s^2 + %s^2 - %s^2}{2}$' % (s3, s1, s2),
            '$P = %s^2 - %s^2$' % (s3, s1)
        ]
        loigiai = (
            'Ta có $P = \\left(%s + %s\\right) \\cdot %s = \\left(%s + %s\\right) \\cdot \\left(%s + %s\\right)$\\\\\n'
            '$= \\left(%s + %s\\right) \\cdot \\left(%s - %s\\right) = %s^2 - %s^2 = %s%s^2 - %s%s^2 = %s^2 - %s^2$.'
        ) % (
            v_21, v_23, v_13, v_21, v_23, v_12, v_23,
            v_23, v_21, v_23, v_21, v_23, v_21, P2, P3, P2, P1, s1, s3
        )
    else:
        expr_p = 'P = \\left(%s + %s\\right) \\cdot %s' % (v_31, v_32, v_12)
        da = '$P = %s^2 - %s^2$' % (s1, s2)
        s = [
            '$P = \\frac{%s^2 + %s^2}{2}$' % (s2, s1),
            '$P = \\frac{%s^2 + %s^2 + %s^2}{3}$' % (s2, s1, s3),
            '$P = \\frac{%s^2 + %s^2 - %s^2}{2}$' % (s2, s1, s3),
            '$P = %s^2 - %s^2$' % (s2, s1)
        ]
        loigiai = (
            'Ta có $P = \\left(%s + %s\\right) \\cdot %s = \\left(%s + %s\\right) \\cdot \\left(%s + %s\\right)$\\\\\n'
            '$= \\left(%s + %s\\right) \\cdot \\left(%s - %s\\right) = %s^2 - %s^2 = %s%s^2 - %s%s^2 = %s^2 - %s^2$.'
        ) % (
            v_31, v_32, v_12, v_31, v_32, v_13, v_32,
            v_32, v_31, v_32, v_31, v_32, v_31, P3, P2, P3, P1, s1, s2
        )
    das1 = random.choice(s)
    s.remove(das1)
    das2 = random.choice(s)
    s.remove(das2)
    das3 = random.choice(s)
    noidungcauhoi = 'Cho tam giác $%s%s%s$ có $%s%s = %s$, $%s%s = %s$, $%s%s = %s$. Tính $%s$.' % (
        P1, P2, P3, P2, P3, s1, P3, P1, s2, P1, P2, s3, expr_p
    )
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

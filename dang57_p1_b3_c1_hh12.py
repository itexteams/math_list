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


def bt_dang57_p1_b3_c1_hh12(self):
    def fmt_term(v):
        if v < 0:
            return '(%s)' % str(v)
        return str(v)

    def fmt_vec(vx, vy, vz):
        return '(%s;%s;%s)' % (str(vx), str(vy), str(vz))

    # Random hai vectơ a, b khác vectơ không, không bằng nhau và không đối nhau
    while True:
        x1, y1, z1 = randint(-5, 5), randint(-5, 5), randint(-5, 5)
        x2, y2, z2 = randint(-5, 5), randint(-5, 5), randint(-5, 5)
        va = (x1, y1, z1)
        vb = (x2, y2, z2)
        if va != (0, 0, 0) and vb != (0, 0, 0) and va != vb and (x1 + x2, y1 + y2, z1 + z2) != (0, 0, 0):
            break

    v_sub = (x1 - x2, y1 - y2, z1 - z2)
    v_add = (x1 + x2, y1 + y2, z1 + z2)
    v_rev = (x2 - x1, y2 - y1, z2 - z1)
    v_neg = (-x1 - x2, -y1 - y2, -z1 - z2)

    op = random.choice(['-', '+'])
    if op == '-':
        ans_vec = v_sub
        distractors = [v_add, v_rev, v_neg]
        expr_str = '\\vec{a}-\\vec{b}'
        calc_str = '(%s-%s;%s-%s;%s-%s)' % (
            str(x1), fmt_term(x2),
            str(y1), fmt_term(y2),
            str(z1), fmt_term(z2),
        )
    else:
        ans_vec = v_add
        distractors = [v_sub, v_rev, v_neg]
        expr_str = '\\vec{a}+\\vec{b}'
        calc_str = '(%s+%s;%s+%s;%s+%s)' % (
            str(x1), fmt_term(x2),
            str(y1), fmt_term(y2),
            str(z1), fmt_term(z2),
        )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Trong không gian $Oxyz$, cho hai vectơ $\\vec{a}%s$ và $\\vec{b}%s$. Tọa độ của vectơ $%s$ là\n'
        % (fmt_vec(*va), fmt_vec(*vb), expr_str)
    )

    # Các đáp án (không có dấu chấm ở cuối)
    da_d = '\\True $%s$' % fmt_vec(*ans_vec)
    da_s1 = '$%s$' % fmt_vec(*distractors[0])
    da_s2 = '$%s$' % fmt_vec(*distractors[1])
    da_s3 = '$%s$' % fmt_vec(*distractors[2])

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Với $\\vec{a}%s$ và $\\vec{b}%s$, ta có:\\\\\n'
        '$%s = %s = %s$.\\\\\n'
        'Vậy tọa độ của vectơ $%s$ là $%s$.'
        % (fmt_vec(*va), fmt_vec(*vb), expr_str, calc_str, fmt_vec(*ans_vec), expr_str, fmt_vec(*ans_vec))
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

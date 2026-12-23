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


def bt_dang42_p1_b2_c1_ds12(self):
    # Random hoành độ bảo toàn thứ tự x_left < x_max < 0 < x_min < x_right
    x_max = random.choice([-1, -2])
    x_left = x_max - random.choice([1, 2])
    x_min = random.choice([1, 2])
    x_right = x_min + random.choice([1, 2, 3])

    # Random tung độ bảo toàn thứ tự y_min < 0 < y_left < y_right < y_max
    y_min = random.choice([-1, -2, -3, -4])
    y_left = random.choice([1, 2])
    y_right = y_left + random.choice([1, 2])
    y_max = y_right + random.choice([1, 2])

    # Hình vẽ TikZ cố định tọa độ điểm, màu black, mô phỏng chuẩn đồ thị trong ảnh
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-2.7,0)--(3.8,0) node[below] {$x$};\n'
        '\\draw[line width=1pt, ->] (0,-2.6)--(0,3.8) node[left] {$y$};\n'
        '\\fill (0,0) circle (1pt) node[below left] {$O$};\n'
        '\\draw[line width=1pt, dashed] (-2,0)--(-2,1)--(0,1);\n'
        '\\draw[line width=1pt, dashed] (-1,0)--(-1,3)--(0,3);\n'
        '\\draw[line width=1pt, dashed] (1,0)--(1,-2)--(0,-2);\n'
        '\\draw[line width=1pt, dashed] (3,0)--(3,2)--(0,2);\n'
        '\\draw[line width=1pt] (-2,1) .. controls (-1.75,2.3) and (-1.35,3) .. (-1,3)\n'
        '  .. controls (-0.55,3) and (0.15,-2) .. (1,-2)\n'
        '  .. controls (1.7,-2) and (2.5,0) .. (3,2);\n'
        '\\fill (-2,0) circle (1pt) node[below] {$%s$};\n'
        '\\fill (-1,0) circle (1pt) node[below] {$%s$};\n'
        '\\fill (1,0) circle (1pt) node[above] {$%s$};\n'
        '\\fill (3,0) circle (1pt) node[below] {$%s$};\n'
        '\\fill (0,-2) circle (1pt) node[left] {$%s$};\n'
        '\\fill (0,1) circle (1pt) node[right] {$%s$};\n'
        '\\fill (0,2) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (0,3) circle (1pt) node[right] {$%s$};\n'
        '\\fill (-2,1) circle (1.5pt) (-1,3) circle (1.5pt) (1,-2) circle (1.5pt) (3,2) circle (1.5pt);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (
            str(x_left), str(x_max), str(x_min), str(x_right),
            str(y_min), str(y_left), str(y_right), str(y_max),
        )
    )

    noidungcauhoi = (
        'Cho hàm số $y = f(x)$ liên tục trên đoạn $[%s; %s]$ và có đồ thị như hình vẽ bên. '
        'Giá trị lớn nhất của hàm số đã cho trên đoạn $[%s; %s]$ bằng bao nhiêu?\n'
        '%s\n'
        % (
            str(x_left), str(x_right),
            str(x_left), str(x_right),
            hinh_ve,
        )
    )

    loigiai = (
        'Quan sát đồ thị hàm số $y = f(x)$ trên đoạn $[%s; %s]$, ta thấy:\\\\\n'
        '- Giá trị lớn nhất của hàm số trên đoạn $[%s; %s]$ là $\\max\\limits_{[%s; %s]} f(x) = %s$, đạt được tại $x = %s$.\\\\\n'
        '- Giá trị nhỏ nhất của hàm số trên đoạn $[%s; %s]$ là $\\min\\limits_{[%s; %s]} f(x) = %s$, đạt được tại $x = %s$.\\\\\n'
        'Vậy giá trị lớn nhất của hàm số đã cho trên đoạn $[%s; %s]$ bằng $%s$.'
        % (
            str(x_left), str(x_right),
            str(x_left), str(x_right), str(x_left), str(x_right), str(y_max), str(x_max),
            str(x_left), str(x_right), str(x_left), str(x_right), str(y_min), str(x_min),
            str(x_left), str(x_right), str(y_max),
        )
    )

    # Sắp xếp và xáo trộn 4 phương án trả lời (không thêm dấu chấm cuối câu)
    list_1 = [
        '\\True $%s$' % str(y_max),
        '$%s$' % str(y_right),
        '$%s$' % str(y_left),
        '$%s$' % str(y_min),
    ]
    random.shuffle(list_1)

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

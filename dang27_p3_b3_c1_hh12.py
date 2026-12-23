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


def bt_dang27_p3_b3_c1_hh12(self):
    # Bộ ba/bộ bốn Pytago nguyên thủy (dx, dy, dz, norm) để quãng đường và tốc độ là số nguyên đẹp
    primitive_pool = [
        (3, 4, 0, 5),
        (5, 12, 0, 13),
        (8, 15, 0, 17),
        (1, 2, 2, 3),
        (2, 3, 6, 7),
        (1, 4, 8, 9),
        (3, 4, 12, 13),
    ]
    px, py, pz, d0 = random.choice(primitive_pool)
    t_min = random.choice([2, 2, 3, 4, 5])

    # Chọn hệ số k sao cho tốc độ v = k * d0 nằm trong [10; 45] km/phút
    k_choices = [k_val for k_val in range(1, 13) if 10 <= k_val * d0 <= 45]
    k = random.choice(k_choices)
    m = k * t_min

    # Đảo thứ tự thành phần ngang và dấu ngẫu nhiên để đa dạng hướng bay
    if random.choice([True, False]):
        px, py = py, px
    dx = random.choice([-1, 1]) * m * px
    dy = random.choice([-1, 1]) * m * py
    dz = (random.choice([-1, 1]) * m * pz) if pz != 0 else 0

    # Chọn điểm xuất phát A sao cho cao độ zA, zB đều dương
    if pz == 0 and random.choice([True, False]):
        xA, yA, zA = 0, 0, random.randint(4, 12)
    else:
        xA = random.randint(-10, 10)
        yA = random.randint(-10, 10)
        z_min = max(3, -dz + 2)
        zA = random.randint(z_min, z_min + 8)

    xB, yB, zB = xA + dx, yA + dy, zA + dz

    dist = m * d0
    speed = dist // t_min

    def fmt_sub(val_b, val_a):
        return "(%s - (%s))" % (val_b, val_a) if val_a < 0 else "(%s - %s)" % (val_b, val_a)

    term_x = fmt_sub(xB, xA)
    term_y = fmt_sub(yB, yA)
    term_z = fmt_sub(zB, zA)

    noidungcauhoi = (
        "Trong không gian $Oxyz$ với đơn vị trên mỗi trục là $\\text{km}$, một máy bay tiêm kích bay thẳng đều "
        "từ điểm $A(%s; %s; %s)$ đến điểm $B(%s; %s; %s)$ trong $%s$ phút. "
        "Máy bay tiêm kích đã bay với tốc độ bao nhiêu $\\text{km/phút}$?\n"
    ) % (xA, yA, zA, xB, yB, zB, t_min)

    loigiai = (
        "Quãng đường máy bay tiêm kích bay từ $A$ đến $B$ là:\\\\ \n"
        "$AB = \\sqrt{%s^2 + %s^2 + %s^2} = \\sqrt{(%s)^2 + (%s)^2 + (%s)^2} = \\sqrt{%s} = %s\\text{ (km)}$.\\\\ \n"
        "Vì máy bay bay thẳng đều trong $%s$ phút nên tốc độ của máy bay tiêm kích là:\\\\ \n"
        "$v = \\dfrac{AB}{%s} = \\dfrac{%s}{%s} = %s\\text{ (km/phút)}$."
    ) % (
        term_x, term_y, term_z,
        dx, dy, dz,
        dist * dist, dist,
        t_min,
        t_min, dist, t_min, speed,
    )

    dapan = ' \\shortans[0]{$%s$} ' % speed

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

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


def bt_dang29_p1_b1_c2_ds12(self):
    # Random mốc thời gian bắt đầu và độ dài mỗi nhóm (gồm 5 nhóm có tần số dương)
    x0 = random.choice([0, 0, 5, 10, 15, 20, 30])
    h = random.choice([10, 15, 20, 25, 30])
    bounds = [x0 + i * h for i in range(6)]
    R = bounds[-1] - bounds[0]

    # Tạo 5 tần số nguyên dương sao cho cỡ mẫu N khác 5h, 4h, h để 4 phương án phân biệt
    while True:
        n1 = random.randint(2, 9)
        n2 = random.randint(8, 16)
        n3 = random.randint(10, 20)
        n4 = random.randint(5, 12)
        n5 = random.randint(2, 8)
        N = n1 + n2 + n3 + n4 + n5
        w1 = 4 * h
        w2 = h
        w3 = N
        if len({R, w1, w2, w3}) == 4:
            break

    noidungcauhoi = (
        "Khảo sát thời gian tập thể dục trong ngày (đơn vị: phút) của một số học sinh khối $12$ "
        "thu được mẫu số liệu ghép nhóm như sau:\n"
        "\\begin{center}\n"
        "\\renewcommand{\\arraystretch}{1.4}\n"
        "\\setlength{\\tabcolsep}{6pt}\n"
        "\\begin{tabular}{|c|c|c|c|c|c|}\n"
        "\\hline\n"
        "\\textbf{Thời gian (phút)} & \\makebox[1.65cm][c]{$[%s; %s)$} & \\makebox[1.65cm][c]{$[%s; %s)$} & \\makebox[1.65cm][c]{$[%s; %s)$} & \\makebox[1.65cm][c]{$[%s; %s)$} & \\makebox[1.65cm][c]{$[%s; %s)$} \\\\\n"
        "\\hline\n"
        "Số học sinh & \\makebox[1.65cm][c]{$%s$} & \\makebox[1.65cm][c]{$%s$} & \\makebox[1.65cm][c]{$%s$} & \\makebox[1.65cm][c]{$%s$} & \\makebox[1.65cm][c]{$%s$} \\\\\n"
        "\\hline\n"
        "\\end{tabular}\n"
        "\\end{center}\n"
        "Khoảng biến thiên của mẫu số liệu ghép nhóm trên bằng\n"
    ) % (
        bounds[0], bounds[1],
        bounds[1], bounds[2],
        bounds[2], bounds[3],
        bounds[3], bounds[4],
        bounds[4], bounds[5],
        n1, n2, n3, n4, n5,
    )

    loigiai = (
        "Trong mẫu số liệu ghép nhóm đã cho, nhóm đầu tiên chứa dữ liệu là $[%s; %s)$ có đầu mút trái là $%s$, "
        "nhóm cuối cùng chứa dữ liệu là $[%s; %s)$ có đầu mút phải là $%s$.\\\\ \n"
        "Vậy khoảng biến thiên của mẫu số liệu ghép nhóm trên là $R = %s - %s = %s$."
    ) % (
        bounds[0], bounds[1], bounds[0],
        bounds[4], bounds[5], bounds[5],
        bounds[5], bounds[0], R,
    )

    # Sắp xếp và xáo trộn 4 phương án trả lời (không thêm dấu chấm cuối câu)
    list_1 = [
        '\\True $%s$' % R,
        '$%s$' % w1,
        '$%s$' % w2,
        '$%s$' % w3,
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

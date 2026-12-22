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


def bt_dang28_p1_b1_c2_ds12(self):
    # Random mốc đầu a1, độ rộng nhóm h, số nhóm k và tần số dương cho mỗi nhóm
    a1 = random.choice([0, 0, 1, 2])
    h = random.choice([1, 2])
    k = random.choice([4, 5, 5, 6])
    freqs = [randint(2, 18) for _ in range(k)]
    total_n = sum(freqs)

    a_last = a1 + k * h
    R = a_last - a1

    # Tạo 3 phương án nhiễu phân biệt và khác đáp án đúng R
    candidates = [
        a_last - h,
        h,
        total_n,
        a_last,
        R + h,
        R - h,
        freqs[0] + freqs[-1],
    ]
    distractors = []
    for val in candidates:
        if val > 0 and val != R and val not in distractors:
            distractors.append(val)
    offset = 1
    while len(distractors) < 3:
        cand = R + offset
        if cand != R and cand not in distractors:
            distractors.append(cand)
        offset += 1
    selected_wrong = distractors[:3]

    da_d = '\\True $%s$' % str(R)
    da_s1 = '$%s$' % str(selected_wrong[0])
    da_s2 = '$%s$' % str(selected_wrong[1])
    da_s3 = '$%s$' % str(selected_wrong[2])

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    # Xây dựng bảng số liệu ghép nhóm
    col_spec = '|l|' + 'c|' * k
    row_nhom = ' & '.join('$[%s;%s)$' % (str(a1 + i * h), str(a1 + (i + 1) * h)) for i in range(k))
    row_tanso = ' & '.join('$%s$' % str(f) for f in freqs)

    bang_so_lieu = (
        '\\begin{center}\n'
        '\\begin{tabular}{%s}\n'
        '\\hline\n'
        '\\textbf{Thời gian (giờ)} & %s \\\\\n'
        '\\hline\n'
        '\\textbf{Số học sinh} & %s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
        % (col_spec, row_nhom, row_tanso)
    )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Thống kê thời gian tự học trong ngày (tính bằng giờ) của $%s$ học sinh được cho trong bảng sau:\n'
        '%s\n'
        'Khoảng biến thiên của mẫu số liệu ghép nhóm trên là:\n'
        % (str(total_n), bang_so_lieu)
    )

    # Nội dung lời giải chi tiết
    loigiai = (
        'Trong mẫu số liệu ghép nhóm đã cho, nhóm đầu tiên có tần số khác $0$ là $[%s;%s)$ nên đầu mút trái của nhóm đầu tiên là $a_1 = %s$.\\\\\n'
        'Nhóm cuối cùng có tần số khác $0$ là $[%s;%s)$ nên đầu mút phải của nhóm cuối cùng là $a_{%s} = %s$.\\\\\n'
        'Khoảng biến thiên của mẫu số liệu ghép nhóm trên là:\\\\\n'
        '$R = a_{%s} - a_1 = %s - %s = %s$.\\\\\n'
        'Vậy khoảng biến thiên của mẫu số liệu ghép nhóm đã cho bằng $%s$.'
        % (
            str(a1), str(a1 + h), str(a1),
            str(a_last - h), str(a_last), str(k + 1), str(a_last),
            str(k + 1), str(a_last), str(a1), str(R),
            str(R),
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

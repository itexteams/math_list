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


def bt_dang12_p3_b2_c1_hh12(self):
    def fmt_sq(val):
        if val < 0:
            return '(%s)^2' % str(val)
        return '%s^2' % str(val)

    nonzero_pool = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
    a1 = random.choice(nonzero_pool)
    a2 = random.choice(nonzero_pool)
    a3 = random.choice(nonzero_pool)
    k = random.choice([-4, -3, -2, 2, 3, 4])

    v_vals = [k * a1, k * a2, k * a3]
    u_vals = [a1, a2, a3]
    coord_names = ['x', 'y', 'z']

    # Chọn vị trí tọa độ đã biết của vectơ v (0, 1 hoặc 2)
    known_idx = random.choice([0, 1, 2])
    unknown_idxs = [idx for idx in range(3) if idx != known_idx]

    v_disp = []
    for idx in range(3):
        if idx == known_idx:
            v_disp.append(str(v_vals[idx]))
        else:
            v_disp.append(coord_names[idx])

    unk1_name = coord_names[unknown_idxs[0]]
    unk2_name = coord_names[unknown_idxs[1]]
    unk1_val = v_vals[unknown_idxs[0]]
    unk2_val = v_vals[unknown_idxs[1]]

    expr_ask = '%s^2 + %s^2' % (unk1_name, unk2_name)
    sq1 = unk1_val ** 2
    sq2 = unk2_val ** 2
    kq = sq1 + sq2

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Trong không gian $Oxyz$, cho hai vectơ $\\vec{u}(%s;%s;%s)$ và $\\vec{v}(%s;%s;%s)$. '
        'Biết rằng, vectơ $\\vec{u}$ cùng phương với vectơ $\\vec{v}$. '
        'Giá trị của $%s$ bằng bao nhiêu?\n'
        % (
            str(a1), str(a2), str(a3),
            v_disp[0], v_disp[1], v_disp[2],
            expr_ask,
        )
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Vì $\\vec{u}(%s;%s;%s) \\ne \\vec{0}$ và hai vectơ $\\vec{u}$, $\\vec{v}$ cùng phương nên tọa độ của chúng tỉ lệ với nhau:\\\\\n'
        '$\\dfrac{%s}{%s} = \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.\\\\\n'
        'Suy ra $\\begin{cases} \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s \\\\ \\dfrac{%s}{%s} = \\dfrac{%s}{%s} = %s \\end{cases} '
        '\\Leftrightarrow \\begin{cases} %s = %s \\\\ %s = %s \\end{cases}$.\\\\\n'
        'Khi đó, $%s = %s + %s = %s + %s = %s$.\\\\\n'
        'Vậy giá trị của $%s$ bằng $%s$.'
        % (
            str(a1), str(a2), str(a3),
            v_disp[0], str(u_vals[0]),
            v_disp[1], str(u_vals[1]),
            v_disp[2], str(u_vals[2]),
            unk1_name, str(u_vals[unknown_idxs[0]]), str(v_vals[known_idx]), str(u_vals[known_idx]), str(k),
            unk2_name, str(u_vals[unknown_idxs[1]]), str(v_vals[known_idx]), str(u_vals[known_idx]), str(k),
            unk1_name, str(unk1_val),
            unk2_name, str(unk2_val),
            expr_ask, fmt_sq(unk1_val), fmt_sq(unk2_val), str(sq1), str(sq2), str(kq),
            expr_ask, str(kq),
        )
    )

    # Xuất câu trắc nghiệm
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

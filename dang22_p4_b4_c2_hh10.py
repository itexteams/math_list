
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


def bt_dang22_p4_b4_c2_hh10(self):
    def fix_signs(s):
        while '--' in s or '- -' in s or '+-' in s or '+ -' in s:
            s = s.replace('--', '+').replace('- -', '+')
            s = s.replace('+-', '-').replace('+ -', '-')
        return s
    def build_board_tikz(x0, y0, targets=None):
        lines = [
            '\\begin{center}',
            '\\begin{tikzpicture}[line width=1pt, scale=0.62, >=stealth]'
        ]
        for i in range(8):
            for j in range(8):
                if (i + j) % 2 == 1:
                    lines.append('\\fill[black!85] (%s,%s) rectangle (%s,%s);' % (i - 0.5, j - 0.5, i + 0.5, j + 0.5))
        lines.append('\\draw[line width=1pt] (-0.5,-0.5) rectangle (7.5,7.5);')
        lines.append('\\draw[->, red!75!black, line width=1pt] (-0.8,0) -- (8.0,0) node[below] {$x$};')
        lines.append('\\draw[->, red!75!black, line width=1pt] (0,-0.8) -- (0,8.0) node[left] {$y$};')
        lines.append('\\node[red!75!black, below left=1pt, font=\\scriptsize] at (0,0) {$O$};')
        for k in range(1, 8):
            lines.append('\\draw[red!75!black, line width=1pt] (%s,-0.08) -- (%s,0.08) node[below=2pt, font=\\scriptsize] {$%s$};' % (k, k, k))
            lines.append('\\draw[red!75!black, line width=1pt] (-0.08,%s) -- (0.08,%s) node[left=2pt, font=\\scriptsize] {$%s$};' % (k, k, k))
        lines.append('\\begin{scope}[shift={(%s,%s)}, scale=0.85]' % (x0, y0))
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (-0.28,-0.36) rectangle (0.28,-0.26);')
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (-0.22,-0.26) -- (0.22,-0.26) -- (0.16,-0.16) -- (-0.16,-0.16) -- cycle;')
        lines.append('\\filldraw[fill=white, draw=black, line width=1pt] (-0.15,-0.16) .. controls (-0.18,0.02) and (-0.12,0.22) .. (-0.02,0.32) -- (0.04,0.38) -- (0.07,0.30) .. controls (0.18,0.24) and (0.24,0.14) .. (0.22,0.06) -- (0.12,0.04) .. controls (0.06,0.08) and (0.02,0.04) .. (0.06,-0.04) -- (0.15,-0.16) -- cycle;')
        lines.append('\\fill (0.08,0.21) circle (1pt);')
        lines.append('\\end{scope}')
        if targets:
            for lbl, px, py in targets:
                lines.append('\\node[red!75!black, font=\\bfseries] at (%s,%s) {$%s$};' % (px, py, lbl))
        lines.append('\\end{tikzpicture}')
        lines.append('\\end{center}\n')
        return '\n'.join(lines)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        x0 = random.randint(1, 6)
        y0 = random.randint(1, 6)
        offsets = [(2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2), (1, 2)]
        labels = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        targets = []
        idx = 0
        for dx, dy in offsets:
            nx, ny = x0 + dx, y0 + dy
            if 0 <= nx <= 7 and 0 <= ny <= 7:
                targets.append((labels[idx], nx, ny))
                idx += 1
        str_names = ', '.join([t[0] for t in targets])
        str_detail = ', '.join(['$%s$ có tọa độ $(%s;%s)$' % (t[0], t[1], t[2]) for t in targets])
        str_final = ', '.join(['%s(%s;%s)' % (t[0], t[1], t[2]) for t in targets])
        tikz_de = build_board_tikz(x0, y0)
        tikz_lg = build_board_tikz(x0, y0, targets)
        text_de = fix_signs(
            'Trong hình bàn cờ vua dưới đây, quân mã đang ở vị trí có tọa độ $(%s;%s)$. '
            'Hỏi sau một nước đi, quân mã có thể đến những vị trí nào?\n' % (x0, y0)
        )
        noidungcauhoi = text_de + tikz_de
        text_lg1 = fix_signs(
            'Quân mã đi theo đường chéo hình chữ nhật có chiều dài $3$ ô, chiều rộng $2$ ô.\\\\\n'
            'Do đó từ vị trí hiện tại, quân mã có thể đi đến các vị trí $%s$ như dưới đây:\n' % str_names
        )
        text_lg2 = fix_signs(
            'Điểm %s.\\\\\n'
            'Vậy quân mã có thể đi đến các vị trí $%s$.\n' % (str_detail, str_final)
        )
        loigiai = text_lg1 + tikz_lg + text_lg2
    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n'+ str(noidungcauhoi)+
        '\\loigiai{ \n'
        +str(loigiai)+'}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content

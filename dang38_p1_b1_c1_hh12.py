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


def bt_dang38_p1_b1_c1_hh12(self):
    # Tọa độ 3D chuẩn của lăng trụ tam giác để xác định chính xác tính bằng nhau của các vectơ
    pts = {
        "A'": (0, 0, 0),
        "B'": (1, 0, 0),
        "C'": (0, 1, 0),
        "A": (0, 0, 1),
        "B": (1, 0, 1),
        "C": (0, 1, 1),
    }

    def vec_coords(p, q):
        return (
            pts[q][0] - pts[p][0],
            pts[q][1] - pts[p][1],
            pts[q][2] - pts[p][2],
        )

    # Danh sách các cạnh có hướng và thông tin mặt bình hành chứa cặp vectơ bằng nhau
    cases = [
        ("B", "C", "B'", "C'", "BCC'B'", "cạnh đáy $BC$ và $B'C'$"),
        ("C", "B", "C'", "B'", "BCC'B'", "cạnh đáy $CB$ và $C'B'$"),
        ("A", "B", "A'", "B'", "ABB'A'", "cạnh đáy $AB$ và $A'B'$"),
        ("B", "A", "B'", "A'", "ABB'A'", "cạnh đáy $BA$ và $B'A'$"),
        ("A", "C", "A'", "C'", "ACC'A'", "cạnh đáy $AC$ và $A'C'$"),
        ("C", "A", "C'", "A'", "ACC'A'", "cạnh đáy $CA$ và $C'A'$"),
        ("B'", "C'", "B", "C", "BCC'B'", "cạnh đáy $B'C'$ và $BC$"),
        ("A'", "B'", "A", "B", "ABB'A'", "cạnh đáy $A'B'$ và $AB$"),
        ("A'", "C'", "A", "C", "ACC'A'", "cạnh đáy $A'C'$ và $AC$"),
        ("A", "A'", "B", "B'", "ABB'A'", "cạnh bên $AA'$ và $BB'$"),
        ("A", "A'", "C", "C'", "ACC'A'", "cạnh bên $AA'$ và $CC'$"),
        ("B", "B'", "C", "C'", "BCC'B'", "cạnh bên $BB'$ và $CC'$"),
        ("A'", "A", "B'", "B", "ABB'A'", "cạnh bên $A'A$ và $B'B$"),
        ("B'", "B", "C'", "C", "BCC'B'", "cạnh bên $B'B$ và $C'C$"),
    ]

    p_q, q_q, p_ans, q_ans, face_name, edge_desc = random.choice(cases)
    target_vec = vec_coords(p_q, q_q)

    # Tập các cặp nhiễu tự nhiên (cạnh khác hướng, cạnh chéo, vectơ đối)
    candidate_pairs = [
        ("A'", "B'"), ("A", "B'"), ("B'", "C"), ("B", "A'"), ("C'", "A"),
        ("A'", "C'"), ("B'", "C'"), ("A", "C'"), ("C", "B'"), ("A", "B"),
        ("B", "C"), ("A", "C"), (q_q, p_q), (q_ans, p_ans),
        ("A", "A'"), ("B", "B'"), ("C", "C'"),
    ]
    distractors = []
    for u, v in candidate_pairs:
        if u != v and vec_coords(u, v) != target_vec:
            cand_str = '$\\overrightarrow{%s%s}$' % (u, v)
            if cand_str not in distractors:
                distractors.append(cand_str)

    random.shuffle(distractors)
    da_d = '\\True $\\overrightarrow{%s%s}$' % (p_ans, q_ans)
    da_s1 = distractors[0]
    da_s2 = distractors[1]
    da_s3 = distractors[2]

    list_1 = [da_d, da_s1, da_s2, da_s3]
    random.shuffle(list_1)

    # Hình vẽ TikZ lăng trụ tam giác ABC.A'B'C' cố định tọa độ chuẩn như ảnh mẫu
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (Ap) at (0,0);\n'
        '\\coordinate (Bp) at (1.1,-0.75);\n'
        '\\coordinate (Cp) at (2.8,0);\n'
        '\\coordinate (A) at (0.4,3.1);\n'
        '\\coordinate (B) at (1.5,2.35);\n'
        '\\coordinate (C) at (3.2,3.1);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(A);\n'
        '\\draw[line width=1pt] (Ap)--(Bp)--(Cp);\n'
        '\\draw[line width=1pt, dashed] (Ap)--(Cp);\n'
        '\\draw[line width=1pt] (A)--(Ap);\n'
        '\\draw[line width=1pt] (B)--(Bp);\n'
        '\\draw[line width=1pt] (C)--(Cp);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (C) circle (1pt) node[above right] {$C$};\n'
        '\\fill (Ap) circle (1pt) node[below left] {$A\'$};\n'
        '\\fill (Bp) circle (1pt) node[below] {$B\'$};\n'
        '\\fill (Cp) circle (1pt) node[below right] {$C\'$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hình lăng trụ $ABC.A\'B\'C\'$ (tham khảo hình vẽ). Vectơ nào sau đây bằng vectơ $\\overrightarrow{%s%s}$?\n'
        '%s\n'
        % (p_q, q_q, hinh_ve)
    )

    # Nội dung lời giải chi tiết
    loigiai = (
        'Trong hình lăng trụ $ABC.A\'B\'C\'$, mặt bên $%s$ là hình bình hành nên cặp %s song song và có độ dài bằng nhau.\\\\\n'
        'Do đó hai vectơ $\\overrightarrow{%s%s}$ và $\\overrightarrow{%s%s}$ có cùng hướng và cùng độ dài.\\\\\n'
        'Vậy $\\overrightarrow{%s%s} = \\overrightarrow{%s%s}$.'
        % (face_name, edge_desc, p_q, q_q, p_ans, q_ans, p_q, q_q, p_ans, q_ans)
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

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


def bt_dang22_p3_b3_c1_hh12(self):
    def fmt_mul(val):
        if val < 0:
            return '(%s)' % str(val)
        return str(val)

    # Random độ dài ba cạnh OA, OB, OC đôi một vuông góc (số chẵn để tọa độ trung điểm nguyên đẹp)
    same_len = random.choice([True, False])
    even_pool = [4, 6, 8, 10, 12, 14, 16, 18]
    if same_len:
        a = random.choice(even_pool)
        b = a
        c = a
        edge_info_str = '$OA = OB = OC = %s$' % str(a)
    else:
        a = random.choice(even_pool)
        b = random.choice(even_pool)
        c = random.choice(even_pool)
        while a == b == c:
            c = random.choice(even_pool)
        edge_info_str = '$OA = %s$, $OB = %s$, $OC = %s$' % (str(a), str(b), str(c))

    pts = {
        'O': (0, 0, 0),
        'A': (a, 0, 0),
        'B': (0, b, 0),
        'C': (0, 0, c),
    }

    # Chọn cạnh chứa trung điểm M và đỉnh còn lại R cùng một đỉnh đầu mút P để lập tích vô hướng
    edge_choice = random.choice([
        ('AC', 'A', 'C', 'B'),
        ('AB', 'A', 'B', 'C'),
        ('BC', 'B', 'C', 'A'),
    ])
    edge_name, p1, p2, rem_pt = edge_choice
    target_pt = random.choice([p1, p2])
    reverse_dir = random.choice([False, True])

    P1 = pts[p1]
    P2 = pts[p2]
    R = pts[rem_pt]
    T = pts[target_pt]
    M = ((P1[0] + P2[0]) // 2, (P1[1] + P2[1]) // 2, (P1[2] + P2[2]) // 2)

    vec_u = T  # \overrightarrow{O target_pt}
    u_name = '\\overrightarrow{O%s}' % target_pt

    if not reverse_dir:
        vec_v = (M[0] - R[0], M[1] - R[1], M[2] - R[2])
        v_name = '\\overrightarrow{%sM}' % rem_pt
    else:
        vec_v = (R[0] - M[0], R[1] - M[1], R[2] - M[2])
        v_name = '\\overrightarrow{M%s}' % rem_pt

    kq = vec_u[0] * vec_v[0] + vec_u[1] * vec_v[1] + vec_u[2] * vec_v[2]

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho tứ diện $OABC$ có các cạnh $OA, OB, OC$ đôi một vuông góc và %s. '
        'Gọi $M$ là trung điểm của cạnh $%s$. '
        'Tích vô hướng $%s \\cdot %s$ bằng bao nhiêu?\n'
        % (edge_info_str, edge_name, u_name, v_name)
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Vì $OA, OB, OC$ đôi một vuông góc nên ta gắn hệ trục tọa độ $Oxyz$ sao cho gốc tọa độ trùng với $O(0;0;0)$ và các tia $Ox, Oy, Oz$ lần lượt trùng với các tia $OA, OB, OC$.\\\\\n'
        'Khi đó ta có tọa độ các điểm: $A(%s;0;0)$, $B(0;%s;0)$, $C(0;0;%s)$.\\\\\n'
        'Vì $M$ là trung điểm của cạnh $%s$ nên tọa độ điểm $M$ là:\\\\\n'
        '$M\\left(\\dfrac{%s + %s}{2}; \\dfrac{%s + %s}{2}; \\dfrac{%s + %s}{2}\\right) = M(%s;%s;%s)$.\\\\\n'
        'Ta có $%s = (%s;%s;%s)$ và $%s = (%s;%s;%s)$.\\\\\n'
        'Do đó tích vô hướng cần tính là:\\\\\n'
        '$%s \\cdot %s = %s \\cdot %s + %s \\cdot %s + %s \\cdot %s = %s$.\\\\\n'
        'Vậy $%s \\cdot %s = %s$.'
        % (
            str(a), str(b), str(c),
            edge_name,
            str(P1[0]), str(P2[0]), str(P1[1]), str(P2[1]), str(P1[2]), str(P2[2]),
            str(M[0]), str(M[1]), str(M[2]),
            u_name, str(vec_u[0]), str(vec_u[1]), str(vec_u[2]),
            v_name, str(vec_v[0]), str(vec_v[1]), str(vec_v[2]),
            u_name, v_name,
            fmt_mul(vec_u[0]), fmt_mul(vec_v[0]),
            fmt_mul(vec_u[1]), fmt_mul(vec_v[1]),
            fmt_mul(vec_u[2]), fmt_mul(vec_v[2]),
            str(kq),
            u_name, v_name, str(kq),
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

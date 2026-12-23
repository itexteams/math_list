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


def bt_dang34_p1_b2_c1_hh12(self):
    # Random ba kích thước nguyên dương đôi một khác nhau để các phương án hoán vị luôn phân biệt
    a, b, c = random.sample(range(2, 10), 3)

    # Random điểm cần tìm tọa độ (ưu tiên B' như bài toán gốc, mở rộng thêm B, A', C')
    target_name = random.choice(["B'", "B'", "B", "A'", "C'"])

    if target_name == "B'":
        ans_tuple = (a, b, c)
        w1_tuple = (b, a, c)
        w2_tuple = (a, b, 0)
        w3_tuple = (c, b, a)
        buoc_giai = (
            "Theo quy tắc hình hộp trong hình hộp chữ nhật $OABC.O'A'B'C'$, ta có:\\\\ \n"
            "$\\overrightarrow{OB'} = \\overrightarrow{OA} + \\overrightarrow{OC} + \\overrightarrow{OO'} "
            "= (%s; 0; 0) + (0; %s; 0) + (0; 0; %s) = (%s; %s; %s)$.\\\\ \n"
            "Do đó tọa độ của điểm $B'$ là $(%s; %s; %s)$."
        ) % (a, b, c, a, b, c, a, b, c)
    elif target_name == "B":
        ans_tuple = (a, b, 0)
        w1_tuple = (b, a, 0)
        w2_tuple = (a, b, c)
        w3_tuple = (0, b, a)
        buoc_giai = (
            "Vì $OABC$ là hình chữ nhật nên theo quy tắc hình bình hành, ta có:\\\\ \n"
            "$\\overrightarrow{OB} = \\overrightarrow{OA} + \\overrightarrow{OC} "
            "= (%s; 0; 0) + (0; %s; 0) = (%s; %s; 0)$.\\\\ \n"
            "Do đó tọa độ của điểm $B$ là $(%s; %s; 0)$."
        ) % (a, b, a, b, a, b)
    elif target_name == "A'":
        ans_tuple = (a, 0, c)
        w1_tuple = (c, 0, a)
        w2_tuple = (0, a, c)
        w3_tuple = (a, b, c)
        buoc_giai = (
            "Vì $OAA'O'$ là hình chữ nhật nên theo quy tắc hình bình hành, ta có:\\\\ \n"
            "$\\overrightarrow{OA'} = \\overrightarrow{OA} + \\overrightarrow{OO'} "
            "= (%s; 0; 0) + (0; 0; %s) = (%s; 0; %s)$.\\\\ \n"
            "Do đó tọa độ của điểm $A'$ là $(%s; 0; %s)$."
        ) % (a, c, a, c, a, c)
    else:
        ans_tuple = (0, b, c)
        w1_tuple = (0, c, b)
        w2_tuple = (b, 0, c)
        w3_tuple = (a, b, c)
        buoc_giai = (
            "Vì $OCC'O'$ là hình chữ nhật nên theo quy tắc hình bình hành, ta có:\\\\ \n"
            "$\\overrightarrow{OC'} = \\overrightarrow{OC} + \\overrightarrow{OO'} "
            "= (0; %s; 0) + (0; 0; %s) = (0; %s; %s)$.\\\\ \n"
            "Do đó tọa độ của điểm $C'$ là $(0; %s; %s)$."
        ) % (b, c, b, c, b, c)

    ans_str = "$(%s; %s; %s)$" % ans_tuple
    w1_str = "$(%s; %s; %s)$" % w1_tuple
    w2_str = "$(%s; %s; %s)$" % w2_tuple
    w3_str = "$(%s; %s; %s)$" % w3_tuple

    # Hình vẽ TikZ giữ cố định tọa độ điểm, nét đen dày 1pt, nét khuất dashed
    tikz_hinh = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (O) at (0,0);\n"
        "\\coordinate (A) at (-1.1,-1.1);\n"
        "\\coordinate (C) at (3.2,0);\n"
        "\\coordinate (B) at (2.1,-1.1);\n"
        "\\coordinate (Op) at (0,2.7);\n"
        "\\coordinate (Ap) at (-1.1,1.6);\n"
        "\\coordinate (Cp) at (3.2,2.7);\n"
        "\\coordinate (Bp) at (2.1,1.6);\n"
        "\\coordinate (Xx) at (-1.5,-1.5);\n"
        "\\coordinate (Yy) at (4.0,0);\n"
        "\\coordinate (Zz) at (0,3.5);\n"
        "\\draw[line width=1pt, dashed] (O)--(A) node[midway, below right] {$%s$};\n"
        "\\draw[line width=1pt, dashed] (O)--(C) node[midway, above] {$%s$};\n"
        "\\draw[line width=1pt, dashed] (O)--(Op) node[midway, right] {$%s$};\n"
        "\\draw[line width=1pt, ->] (A)--(Xx) node[below right] {$x$};\n"
        "\\draw[line width=1pt, ->] (C)--(Yy) node[below] {$y$};\n"
        "\\draw[line width=1pt, ->] (Op)--(Zz) node[left] {$z$};\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--(Cp)--(Op)--(Ap)--cycle;\n"
        "\\draw[line width=1pt] (Ap)--(Bp)--(Cp);\n"
        "\\draw[line width=1pt] (B)--(Bp);\n"
        "\\fill (O) circle (1pt) node[above left] {$O$};\n"
        "\\fill (A) circle (1pt) node[left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below] {$B$};\n"
        "\\fill (C) circle (1pt) node[above right] {$C$};\n"
        "\\fill (Op) circle (1pt) node[above left] {$O'$};\n"
        "\\fill (Ap) circle (1pt) node[left] {$A'$};\n"
        "\\fill (Bp) circle (1pt) node[above left] {$B'$};\n"
        "\\fill (Cp) circle (1pt) node[above right] {$C'$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    ) % (a, b, c)

    noidungcauhoi = (
        "Trong không gian $Oxyz$, cho hình hộp chữ nhật $OABC.O'A'B'C'$. "
        "Biết $A$, $C$, $O'$ lần lượt nằm trên các tia $Ox$, $Oy$, $Oz$ và "
        "$OA = %s$, $OC = %s$, $OO' = %s$ (tham khảo hình vẽ kèm theo).\n"
        "%s"
        "Tọa độ của điểm $%s$ là\n"
    ) % (a, b, c, tikz_hinh, target_name)

    loigiai = (
        "Vì $A$ nằm trên tia $Ox$ và $OA = %s$ nên điểm $A$ có tọa độ $(%s; 0; 0)$, suy ra $\\overrightarrow{OA} = (%s; 0; 0)$.\\\\ \n"
        "Vì $C$ nằm trên tia $Oy$ và $OC = %s$ nên điểm $C$ có tọa độ $(0; %s; 0)$, suy ra $\\overrightarrow{OC} = (0; %s; 0)$.\\\\ \n"
        "Vì $O'$ nằm trên tia $Oz$ và $OO' = %s$ nên điểm $O'$ có tọa độ $(0; 0; %s)$, suy ra $\\overrightarrow{OO'} = (0; 0; %s)$.\\\\ \n"
        "%s"
    ) % (a, a, a, b, b, b, c, c, c, buoc_giai)

    # Sắp xếp và xáo trộn 4 phương án trả lời (không có dấu chấm cuối câu)
    list_1 = ['\\True ' + ans_str, w1_str, w2_str, w3_str]
    random.shuffle(list_1)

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

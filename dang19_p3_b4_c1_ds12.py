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
    QApplication, QPushButton, QMainWindow, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D


def bt_dang19_p3_b4_c1_ds12(self):
    # Hàm f(x) = (c*x^2 - b*x + m)/(x - n) với b = c*n, m = c*n^2
    # Đồ thị luôn bất biến theo phép co dãn trục: TCĐ x = n, TCX y = cx, đi qua (0; -b)
    c = random.choice([1, 1, 2, 3, 4])
    n = random.choice([1, 2, 3, 4, 5])
    b = c * n
    m = c * (n ** 2)
    y_int = -b
    kq = m + n

    c_str = '' if c == 1 else str(c)
    bx_str = 'x' if b == 1 else ('%sx' % str(b))

    # Hình vẽ TikZ cố định tọa độ điểm, bám sát hình dạng 100% ảnh gốc
    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt, ->] (-2.6,0)--(4.6,0) node[below] {$x$};\n'
        '\\draw[line width=1pt, ->] (0,-3.3)--(0,4.8) node[left] {$y$};\n'
        '\\draw[line width=1pt, dashed] (1,-3.1)--(1,4.6);\n'
        '\\draw[line width=1pt, dashed] (-2.3,-2.3)--(4.3,4.3);\n'
        '\\draw[line width=1pt, smooth, samples=100, domain=-2.2:0.72] plot (\\x, {\\x + 1/(\\x - 1)});\n'
        '\\draw[line width=1pt, smooth, samples=100, domain=1.32:4.1] plot (\\x, {\\x + 1/(\\x - 1)});\n'
        '\\fill (0,0) circle (1pt) node[above left] {$O$};\n'
        '\\fill (1,0) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (1,1) circle (1pt);\n'
        '\\fill (0,-1) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        % (str(n), str(y_int))
    )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hàm số $y = f(x) = \\dfrac{%sx^2 - %s + m}{x - n}$ (với $m, n$ là hằng số) có đồ thị như hình vẽ:\n'
        '%s'
        'Giá trị của $m + n$ bằng bao nhiêu?\n'
        % (c_str, bx_str, tikz_code)
    )

    # Đáp án
    dapan = '\\shortans[0]{$%s$}\n' % str(kq)

    # Nội dung lời giải chi tiết
    loigiai = (
        'Quan sát đồ thị hàm số ta thấy:\\\\\n'
        '- Đường tiệm cận đứng của đồ thị hàm số là đường thẳng $x = %s$.\\\\\n'
        'Mặt khác, phương trình đường tiệm cận đứng của đồ thị hàm số $y = \\dfrac{%sx^2 - %s + m}{x - n}$ là $x = n$ nên $n = %s$.\\\\\n'
        '- Đồ thị hàm số đi qua điểm có tọa độ $(0;%s)$ (giao điểm với trục tung $Oy$) nên ta có:\\\\\n'
        '$f(0) = %s \\Leftrightarrow \\dfrac{0 - 0 + m}{0 - %s} = %s \\Leftrightarrow \\dfrac{m}{-%s} = %s \\Leftrightarrow m = %s$.\\\\\n'
        '(Kiểm tra lại: với $m = %s$ và $n = %s$ thì $%s \\cdot %s^2 - %s \\cdot %s + %s = %s \\ne 0$, thỏa mãn điều kiện không suy biến).\\\\\n'
        'Vậy $m + n = %s + %s = %s$.'
        % (
            str(n),
            c_str, bx_str, str(n),
            str(y_int),
            str(y_int), str(n), str(y_int), str(n), str(y_int), str(m),
            str(m), str(n), str(c), str(n), str(b), str(n), str(m), str(m),
            str(m), str(n), str(kq),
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

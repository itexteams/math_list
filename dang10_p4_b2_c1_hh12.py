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


def bt_dang10_p4_b2_c1_hh12(self):
    def fmt_frac(fr):
        if fr.denominator == 1:
            return '%s' % fr.numerator
        return '\\dfrac{%s}{%s}' % (fr.numerator, fr.denominator)

    candidates = []
    for L_c in (6, 8, 10, 12, 14):
        for W_c in (4, 6, 8, 10):
            if W_c < L_c:
                for H_c in (4, 6, 8):
                    if H_c <= W_c + 2:
                        candidates.append((L_c, W_c, H_c))

    L, W, H = random.choice(candidates)

    xI = L // 2
    yI = W // 2
    zI = H

    xK = L
    yK = W
    zK = H // 2

    yIp = -yI

    vx = xK - xI
    vy = yK - yIp
    vz = zK - zI

    a_val = Fraction(2 * L, 3)
    b_val = Fraction(5 * H, 6)
    a_str = fmt_frac(a_val)
    b_str = fmt_frac(b_val)

    tikz_code = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (-2.1,-1.5);\n'
        '\\coordinate (D) at (4.0,0);\n'
        '\\coordinate (C) at (1.9,-1.5);\n'
        '\\coordinate (Ap) at (0,2.4);\n'
        '\\coordinate (Bp) at (-2.1,0.9);\n'
        '\\coordinate (Dp) at (4.0,2.4);\n'
        '\\coordinate (Cp) at (1.9,0.9);\n'
        '\\coordinate (I) at (0.95,1.65);\n'
        '\\coordinate (K) at (1.9,-0.3);\n'
        '\\draw[line width=1pt, dashed] (A)--(B) (A)--(D) (A)--(Ap);\n'
        '\\draw[line width=1pt] (B)--(C)--(D) (B)--(Bp) (C)--(Cp) (D)--(Dp) (Ap)--(Bp)--(Cp)--(Dp)--cycle;\n'
        '\\draw[line width=1pt] (Ap)--(Cp) (Bp)--(Dp);\n'
        '\\draw[line width=1pt, ->] (B)--(-2.9,-2.07) node[above left] {$x$};\n'
        '\\draw[line width=1pt, ->] (D)--(5.1,0) node[above] {$y$};\n'
        '\\draw[line width=1pt, ->] (Ap)--(0,3.6) node[left] {$z$};\n'
        '\\fill (A) circle (1pt) node[shift={(-0.62,0.16)}] {$A \\equiv O$};\n'
        '\\fill (B) circle (1pt) node[above left] {$B$};\n'
        '\\fill (C) circle (1pt) node[below] {$C$};\n'
        '\\fill (D) circle (1pt) node[below] {$D$};\n'
        '\\fill (Ap) circle (1pt) node[above left] {$A\'$};\n'
        '\\fill (Bp) circle (1pt) node[left] {$B\'$};\n'
        '\\fill (Cp) circle (1pt) node[below right] {$C\'$};\n'
        '\\fill (Dp) circle (1pt) node[above right] {$D\'$};\n'
        '\\fill (I) circle (1pt) node[shift={(0.0,0.22)}] {$I$};\n'
        '\\fill (K) circle (1.2pt) node[right] {$K$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
    )

    noidungcauhoi = (
        'Một nhà kho dạng hình hộp chữ nhật $ABCD.A\'B\'C\'D\'$ có chiều dài $AB = %s\\text{ m}$, chiều rộng $AD = %s\\text{ m}$ '
        'và chiều cao $AA\' = %s\\text{ m}$. Chọn hệ trục tọa độ $Oxyz$ như hình vẽ (đơn vị trên mỗi trục là mét). '
        'Một bóng đèn được treo tại tâm $I$ của trần nhà $A\'B\'C\'D\'$ và một camera giám sát gắn tại trung điểm $K$ của cạnh $CC\'$.\n'
        + tikz_code +
        '\\textbf{a)} Tìm tọa độ của bóng đèn được treo tại điểm $I$.\\\\ \n'
        '\\textbf{b)} Người ta muốn mắc hai đoạn dây điện đi thẳng từ vị trí ổ điện $M$ nằm trên mặt phẳng $(AA\'B\'B)$ '
        'đến vị trí bóng đèn treo tại $I$ và đến camera giám sát gắn tại $K$. '
        'Xác định tọa độ điểm $M$ để việc lắp đặt đó tốn ít dây điện nhất.'
    ) % (L, W, H)

    loigiai = (
        '\\textbf{a)} Theo bài ra ta có $A\'(0; 0; %s)$ và $C\'(%s; %s; %s)$.\\\\ \n'
        'Vì $I$ là tâm trần nhà $A\'B\'C\'D\'$ (trung điểm của $A\'C\'$) nên $I(%s; %s; %s)$.\\\\ \n'
        '\\textbf{b)} Ta có $C(%s; %s; 0)$. Do $K$ là trung điểm của $CC\'$ nên $K(%s; %s; %s)$.\\\\ \n'
        'Theo bài ra có $M \\in (AA\'B\'B) \\Rightarrow M \\in (Oxz)$.\\\\ \n'
        'Dễ thấy hai điểm $I, K$ nằm cùng phía so với $(Oxz)$ (do $y_I = %s > 0$ và $y_K = %s > 0$). '
        'Gọi $I\'$ là điểm đối xứng với $I$ qua mặt phẳng $(Oxz) \\Rightarrow I\'(%s; %s; %s)$.\\\\ \n'
        'Khi đó, việc lắp đặt hai đoạn dây từ $M$ đến $I$ và $K$ tốn ít dây điện nhất khi tổng độ dài $MI + MK$ nhỏ nhất.\\\\ \n'
        'Ta có $MI + MK = MI\' + MK \\ge I\'K$. Vậy $MI + MK$ nhỏ nhất bằng $I\'K$ khi và chỉ khi ba điểm $I\', M, K$ thẳng hàng.\\\\ \n'
        'Gọi $M(a; 0; b)$, ta có $\\overrightarrow{I\'K} = (%s; %s; %s)$ và $\\overrightarrow{I\'M} = (a - %s; %s; b - %s)$.\\\\ \n'
        'Ba điểm $I\', M, K$ thẳng hàng khi và chỉ khi '
        '$\\begin{cases} \\dfrac{a - %s}{%s} = \\dfrac{1}{3} \\\\[8pt] \\dfrac{b - %s}{%s} = \\dfrac{1}{3} \\end{cases} \\Rightarrow \\begin{cases} a = %s \\\\[6pt] b = %s \\end{cases}$.\\\\ \n'
        'Vậy $M\\left(%s; 0; %s\\right)$.'
    ) % (
        H, L, W, H,
        xI, yI, zI,
        L, W, xK, yK, zK,
        yI, yK,
        xI, yIp, zI,
        vx, vy, vz, xI, yI, zI,
        xI, vx, zI, vz, a_str, b_str,
        a_str, b_str
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

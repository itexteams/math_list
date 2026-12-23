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


def bt_dang29_p3_b3_c1_hh12(self):
    def fmt_fr_vi(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        s = ('%s' % float(fr)).rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Random kích thước phòng học hình hộp chữ nhật (L: Ox, W: Oy, H: Oz) và vị trí P, M hợp lý
    L_val = random.choice([8, 9, 9, 10, 12])
    W_val = random.choice([5, 6, 6, 7, 8])
    H_tenths = random.choice([32, 34, 36, 38, 40, 42])

    xP_tenths = random.choice([10, 15, 20])
    zP_tenths = random.choice(list(range(10, H_tenths - 14, 2)))
    zM_tenths = H_tenths - random.choice([4, 5, 6, 8])

    L = Fraction(L_val)
    W = Fraction(W_val)
    H = Fraction(H_tenths, 10)

    x_P = Fraction(xP_tenths, 10)
    z_P = Fraction(zP_tenths, 10)

    x_M = Fraction(L_val, 2)
    y_M = Fraction(W_val, 2)
    z_M = Fraction(zM_tenths, 10)

    # Tọa độ các điểm P, A, B, C, M và độ dài từng đoạn dây điện
    PA = H - z_P
    AB = x_M - x_P
    BC = y_M
    CM = H - z_M
    total_len = PA + AB + BC + CM

    L_s = fmt_fr_vi(L)
    W_s = fmt_fr_vi(W)
    H_s = fmt_fr_vi(H)
    xP_s = fmt_fr_vi(x_P)
    zP_s = fmt_fr_vi(z_P)
    xM_s = fmt_fr_vi(x_M)
    yM_s = fmt_fr_vi(y_M)
    zM_s = fmt_fr_vi(z_M)
    PA_s = fmt_fr_vi(PA)
    AB_s = fmt_fr_vi(AB)
    BC_s = fmt_fr_vi(BC)
    CM_s = fmt_fr_vi(CM)
    total_s = fmt_fr_vi(total_len)

    # Hình vẽ TikZ cố định tọa độ hình hộp và điểm, đường dây điện P -> A -> B -> C -> M màu đỏ nổi bật
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (Ox_c) at (-2.6,-1.6);\n'
        '\\coordinate (Oy_c) at (4.6,0);\n'
        '\\coordinate (Oz_c) at (0,2.7);\n'
        '\\coordinate (Oxy_c) at (2.0,-1.6);\n'
        '\\coordinate (Tx) at (-2.6,1.1);\n'
        '\\coordinate (Ty) at (4.6,2.7);\n'
        '\\coordinate (Txy) at (2.0,1.1);\n'
        '\\coordinate (Px0) at (-0.45,-0.28);\n'
        '\\coordinate (Mx0) at (-1.30,-0.80);\n'
        '\\coordinate (My0) at (2.30,0);\n'
        '\\coordinate (Mxy) at (1.00,-0.80);\n'
        '\\coordinate (P) at (-0.45,0.82);\n'
        '\\coordinate (A) at (-0.45,2.42);\n'
        '\\coordinate (B) at (-1.30,1.90);\n'
        '\\coordinate (C) at (1.00,1.90);\n'
        '\\coordinate (M) at (1.00,1.32);\n'
        '\\draw[line width=1pt, dashed] (O)--(Ox_c);\n'
        '\\draw[line width=1pt, dashed] (O)--(Oy_c);\n'
        '\\draw[line width=1pt, dashed] (O)--(Oz_c);\n'
        '\\draw[line width=1pt, ->] (Ox_c)--(-3.2,-1.97) node[below] {$x$};\n'
        '\\draw[line width=1pt, ->] (Oy_c)--(5.4,0) node[below] {$y$};\n'
        '\\draw[line width=1pt, ->] (Oz_c)--(0,3.55) node[left] {$z$};\n'
        '\\draw[line width=1pt] (Ox_c)--(Oxy_c)--(Oy_c);\n'
        '\\draw[line width=1pt] (Ox_c)--(Tx) (Oxy_c)--(Txy) (Oy_c)--(Ty);\n'
        '\\draw[line width=1pt] (Oz_c)--(Tx)--(Txy)--(Ty)--cycle;\n'
        '\\draw[line width=0.8pt, dotted] (P)--(Px0);\n'
        '\\draw[line width=0.8pt, dotted] (M)--(Mxy) (Mx0)--(Mxy)--(My0);\n'
        '\\draw[red, line width=1.6pt] (P)--(A)--(B)--(C)--(M);\n'
        '\\fill[red] (P) circle (1.6pt) node[left, text=black] {$P$};\n'
        '\\fill[red] (A) circle (1.6pt) node[above left, text=black] {$A$};\n'
        '\\fill[red] (B) circle (1.6pt) node[above left, text=black] {$B$};\n'
        '\\fill[red] (C) circle (1.6pt) node[above right, text=black] {$C$};\n'
        '\\fill[red] (M) circle (1.6pt) node[right, text=black] {$M$};\n'
        '\\node[below right] at (O) {$O$};\n'
        '\\node[below right] at (Px0) {$%s$};\n'
        '\\node[above left] at (Mx0) {$%s$};\n'
        '\\node[above right] at (My0) {$%s$};\n'
        '\\node[below] at (-0.3,-1.6) {$%s\\text{ m}$};\n'
        '\\node[below right] at (3.3,-0.8) {$%s\\text{ m}$};\n'
        '\\node[right] at (4.6,1.35) {$%s\\text{ m}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (xP_s, xM_s, yM_s, W_s, L_s, H_s)
    )

    noidungcauhoi = (
        'Một phòng học thông minh tại một trường THPT trên địa bàn tỉnh Lạng Sơn có dạng hình hộp chữ nhật với chiều dài $%s\\text{ m}$, chiều rộng $%s\\text{ m}$ và chiều cao $%s\\text{ m}$ (hình vẽ bên). '
        'Chọn hệ trục tọa độ $Oxyz$ sao cho gốc $O$ trùng với một góc phòng dưới sàn nhà, mặt phẳng $(Oxy)$ trùng với mặt sàn, tia $Ox$ dọc theo chiều dài phòng, tia $Oy$ dọc theo chiều rộng phòng và tia $Oz$ hướng thẳng đứng lên trần nhà (đơn vị trên mỗi trục là mét). '
        'Hộp kĩ thuật nguồn điện đặt tại điểm $P$ gắn trên bức tường thuộc mặt phẳng $(Oxz)$, cách mặt phẳng $(Oyz)$ một khoảng $%s\\text{ m}$ và cách mặt sàn $%s\\text{ m}$. '
        'Máy chiếu đặt tại vị trí $M$ nằm chính giữa chiều rộng phòng, cách mặt phẳng $(Oyz)$ một khoảng $%s\\text{ m}$ và cách mặt sàn $%s\\text{ m}$. '
        'Kĩ thuật viên đi đường dây điện căng thẳng theo đường gấp khúc $P \\to A \\to B \\to C \\to M$: '
        'từ $P$ đi thẳng đứng lên mép trần tại $A$, đi dọc mép giao giữa trần và tường $(Oxz)$ đến điểm $B$ (cùng hoành độ với $M$), '
        'rẽ vuông góc đi trên trần đến điểm treo $C$ ngay phía trên $M$, rồi đi thẳng đứng theo thanh treo xuống máy chiếu $M$. '
        'Hỏi tổng chiều dài dây điện đi theo tuyến trên (không tính phần dây dự phòng) là bao nhiêu mét?\n'
        '%s\n'
        % (L_s, W_s, H_s, xP_s, zP_s, xM_s, zM_s, hinh_ve)
    )

    loigiai = (
        'Theo giả thiết, phòng học có chiều dài $%s\\text{ m}$ (theo $Ox$), chiều rộng $%s\\text{ m}$ (theo $Oy$) và chiều cao $%s\\text{ m}$ (theo $Oz$), nên mặt phẳng trần nhà có phương trình $z = %s$.\\\\\n'
        'Ta xác định tọa độ các điểm trên tuyến dây điện như sau:\\\\\n'
        '- Điểm $P$ thuộc mặt phẳng $(Oxz)$ ($y_P = 0$), cách $(Oyz)$ một khoảng $%s\\text{ m}$ và cách sàn $%s\\text{ m}$ nên $P(%s; 0; %s)$.\\\\\n'
        '- Điểm $A$ nằm trên mép trần (giao tuyến trần $z = %s$ và tường $(Oxz)$) ngay phía trên $P$ nên $A(%s; 0; %s)$.\\\\\n'
        '- Máy chiếu $M$ nằm chính giữa chiều rộng phòng ($y_M = \\dfrac{%s}{2} = %s$), cách $(Oyz)$ khoảng $%s\\text{ m}$ và cách sàn $%s\\text{ m}$ nên $M(%s; %s; %s)$.\\\\\n'
        '- Điểm $B$ nằm trên mép trần thuộc $(Oxz)$ và cùng hoành độ với $M$ nên $B(%s; 0; %s)$.\\\\\n'
        '- Điểm $C$ nằm trên trần ngay phía trên $M$ nên $C(%s; %s; %s)$.\\\\\n'
        'Độ dài từng đoạn dây điện là:\\\\\n'
        '- $PA = %s - %s = %s\\text{ (m)}$.\\\\\n'
        '- $AB = %s - %s = %s\\text{ (m)}$.\\\\\n'
        '- $BC = %s - 0 = %s\\text{ (m)}$.\\\\\n'
        '- $CM = %s - %s = %s\\text{ (m)}$.\\\\\n'
        'Vậy tổng chiều dài dây điện cần dùng là:\n'
        '$$L_{\\text{dây}} = PA + AB + BC + CM = %s + %s + %s + %s = %s\\text{ (m)}.$$'
    ) % (
        L_s, W_s, H_s, H_s,
        xP_s, zP_s, xP_s, zP_s,
        H_s, xP_s, H_s,
        W_s, yM_s, xM_s, zM_s, xM_s, yM_s, zM_s,
        xM_s, H_s,
        xM_s, yM_s, H_s,
        H_s, zP_s, PA_s,
        xM_s, xP_s, AB_s,
        yM_s, BC_s,
        H_s, zM_s, CM_s,
        PA_s, AB_s, BC_s, CM_s, total_s
    )

    dapan = ' \\shortans[0]{$%s$} ' % total_s

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

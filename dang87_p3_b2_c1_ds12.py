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


def bt_dang87_p3_b2_c1_ds12(self):
    def fmt_fr_vi(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        s = ('%s' % float(fr)).rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Chọn bộ thông số theo bộ ba Pytago (c_land, k, c_sub) sao cho x0, chi phí (triệu đồng) và kết quả (tỉ đồng) gọn đẹp
    triples = [
        (6, 8, 10),
        (8, 6, 10),
        (9, 12, 15),
        (12, 9, 15),
        (5, 12, 13),
        (12, 5, 13),
        (10, 24, 26),
        (8, 15, 17),
    ]
    valid_configs = []
    for c_land, k, c_sub in triples:
        for W in [60, 75, 80, 90, 100, 120, 150, 160, 180]:
            if (c_land * W) % k != 0:
                continue
            x0 = (c_land * W) // k
            AM0 = (c_sub * W) // k
            for D in [200, 240, 250, 300, 320, 350, 400, 450]:
                if D <= x0 + 40:
                    continue
                C_trieu = c_land * D + k * W
                C_ti = Fraction(C_trieu, 1000)
                if C_ti.denominator not in (1, 2, 5, 10, 20, 25):
                    continue
                ans_str = fmt_fr_vi(C_ti)
                if len(ans_str) > 4:
                    continue
                valid_configs.append((W, D, c_sub, c_land, k, x0, AM0, C_trieu, C_ti))

    W, D, c_sub, c_land, k, x0, AM0, C_trieu, C_ti = random.choice(valid_configs)
    ans_str = fmt_fr_vi(C_ti)
    MB0 = D - x0
    cost_sub_x0 = c_sub * AM0
    cost_land_x0 = c_land * MB0

    # Hình vẽ TikZ minh họa sông Kỳ Cùng và tuyến ống nước (đồng bộ bề rộng W và khoảng cách D theo đề bài)
    hinh_ve = (
        '\\begin{center}\n'
        '\\scalebox{0.52}{\n'
        '\\begin{tikzpicture}[x=1cm,y=1cm, line cap=round,line join=round]\n'
        '\\definecolor{mydarkblue}{RGB}{32,58,86}\n'
        '\\definecolor{mywater}{RGB}{72,182,212}\n'
        '\\definecolor{mywaterlight}{RGB}{145,222,238}\n'
        '\\definecolor{mywaterdark}{RGB}{48,136,172}\n'
        '\\definecolor{mygrass}{RGB}{146,196,98}\n'
        '\\definecolor{mygrasslight}{RGB}{192,222,125}\n'
        '\\definecolor{mygrassdark}{RGB}{88,138,62}\n'
        '\\definecolor{mybrown}{RGB}{152,110,72}\n'
        '\\definecolor{mylightbrown}{RGB}{224,202,162}\n'
        '\\definecolor{mygray}{RGB}{138,148,154}\n'
        '\\definecolor{mydarkgray}{RGB}{65,72,78}\n'
        '\\definecolor{mywhite}{RGB}{248,250,252}\n'
        '\\path[use as bounding box] (0,0) rectangle (20,10.5);\n'
        '\\fill[mygrasslight] (0,7.5) rectangle (20,10.5);\n'
        '\\fill[mygrass] (0,7.5) .. controls (3,8.1) and (6,7.4) .. (10,7.8)\n'
        '.. controls (14,8.2) and (17,7.5) .. (20,7.9) -- (20,10.5) -- (0,10.5) -- cycle;\n'
        '\\fill[mylightbrown!80] (0,8.2) .. controls (3,7.9) and (6,8.8) .. (9,8.9)\n'
        '.. controls (12,9.0) and (15,8.3) .. (20,8.6)\n'
        '-- (20,9.4) .. controls (16,9.1) and (12,9.8) .. (9,9.6)\n'
        '.. controls (6,9.4) and (3,8.6) .. (0,9.0) -- cycle;\n'
        '\\foreach \\x/\\y/\\r in {0.4/10.1/0.6, 1.5/10.2/0.7, 5.2/10.1/0.65, 6.1/10.3/0.55,\n'
        '12.0/10.2/0.6, 13.8/10.1/0.7, 15.2/10.2/0.8, 17.5/10.1/0.7, 19.2/10.0/0.65} {\n'
        '\\fill[mygrassdark] (\\x,\\y) circle (\\r);\n'
        '\\fill[mygrass] (\\x-0.15,\\y+0.15) circle ({\\r*0.7});\n'
        '}\n'
        '\\fill[mygrassdark] (16.4,8.3) circle (0.55);\n'
        '\\fill[mygrass] (16.2,8.45) circle (0.42);\n'
        '\\fill[mygrassdark] (17.0,8.25) circle (0.42);\n'
        '\\begin{scope}[shift={(0.6,8.45)}, scale=0.95]\n'
        '\\fill[mylightbrown!70] (0,0) rectangle (4.2,1.65);\n'
        '\\fill[mywater!70] (0.2,0.18) rectangle (1.65,1.25);\n'
        '\\fill[mywater!55] (2.05,0.28) rectangle (3.55,1.25);\n'
        '\\draw[mydarkgray, line width=0.8pt] (0.2,0.18) rectangle (1.65,1.25);\n'
        '\\draw[mydarkgray, line width=0.8pt] (2.05,0.28) rectangle (3.55,1.25);\n'
        '\\fill[mywhite] (1.35,0.85) rectangle (2.45,1.65);\n'
        '\\draw[mydarkgray, line width=0.8pt] (1.35,0.85) rectangle (2.45,1.65);\n'
        '\\fill[mygray!70!blue] (1.2,1.6) -- (1.9,1.95) -- (2.6,1.6) -- cycle;\n'
        '\\draw[mydarkgray, line width=0.8pt] (1.2,1.6) -- (1.9,1.95) -- (2.6,1.6) -- cycle;\n'
        '\\fill[mydarkblue!70] (1.55,0.95) rectangle (1.95,1.45);\n'
        '\\draw[mygray, line width=3pt] (1.35,1.25) -- (0.9,1.25) -- (0.9,0.75);\n'
        '\\draw[mygray, line width=3pt] (2.45,1.25) -- (2.8,1.25) -- (2.8,0.82);\n'
        '\\draw[mydarkgray!70, line width=0.7pt] (0,0) rectangle (4.2,1.65);\n'
        '\\foreach \\fx in {0.6,1.2,...,3.6} {\n'
        '\\draw[mydarkgray!60, line width=0.5pt] (\\fx,0) -- (\\fx,1.65);\n'
        '}\n'
        '\\end{scope}\n'
        '\\fill[mywater] (0,2.85) rectangle (20,7.55);\n'
        '\\shade[top color=mywaterdark, bottom color=mywater, opacity=0.45] (0,6.6) rectangle (20,7.55);\n'
        '\\shade[top color=mywaterlight, bottom color=mywater, opacity=0.55] (0,4.5) rectangle (20,6.5);\n'
        '\\shade[top color=mywater, bottom color=mywaterdark, opacity=0.4] (0,2.85) rectangle (20,4.0);\n'
        '\\foreach \\rx/\\ry/\\rw in {1.5/6.8/1.8, 5.8/6.3/2.4, 9.5/6.9/2.2, 14.0/6.2/2.8, 17.5/6.8/1.9,\n'
        '3.2/5.4/2.0, 8.2/5.1/2.5, 12.2/5.6/2.1, 16.5/5.0/2.6,\n'
        '1.8/4.1/1.6, 6.2/4.3/2.2, 11.0/3.8/2.8, 15.2/4.0/2.4} {\n'
        '\\fill[white, opacity=0.22] (\\rx,\\ry) ellipse (\\rw cm and 0.14 cm);\n'
        '}\n'
        '\\fill[mylightbrown] (0,0) rectangle (20,2.85);\n'
        '\\fill[mygrass] (0,2.35) .. controls (2.5,2.9) and (5.5,2.2) .. (8.5,2.6)\n'
        '.. controls (11.5,2.9) and (15.0,2.2) .. (20,2.75)\n'
        '-- (20,2.95) -- (0,2.95) -- cycle;\n'
        '\\foreach \\px/\\py/\\pr in {1.2/2.65/0.22, 4.0/2.88/0.25, 4.6/2.55/0.16, 6.2/2.4/0.18,\n'
        '8.5/2.3/0.15, 11.4/2.25/0.14, 15.2/2.35/0.16, 18.0/2.45/0.18} {\n'
        '\\fill[mygray!70] (\\px,\\py) ellipse [x radius=\\pr cm, y radius=\\pr*0.6 cm];\n'
        '\\draw[mydarkgray!60, line width=0.5pt] (\\px,\\py) ellipse [x radius=\\pr cm, y radius=\\pr*0.6 cm];\n'
        '}\n'
        '\\fill[mygrassdark] (0,0) .. controls (0.5,1.2) and (1.4,1.3) .. (1.8,0.5)\n'
        '.. controls (2.4,1.1) and (3.2,0.9) .. (3.5,0) -- cycle;\n'
        '\\fill[mygrass] (0,0) .. controls (0.4,0.8) and (1.0,0.9) .. (1.4,0.2) -- (0,0) -- cycle;\n'
        '\\begin{scope}[shift={(14.8,0.0)}, scale=0.95]\n'
        '\\fill[mylightbrown!90] (0.2,0.0) rectangle (1.6,1.1);\n'
        '\\fill[mybrown!90!red] (0.0,0.9) -- (0.9,1.75) -- (1.8,0.9) -- cycle;\n'
        '\\draw[mydarkgray, line width=0.6pt] (0.0,0.9) -- (0.9,1.75) -- (1.8,0.9) -- cycle;\n'
        '\\fill[mydarkblue!40] (0.5,0.35) rectangle (0.9,0.7);\n'
        '\\fill[mywhite!90!gray] (2.0,0.0) rectangle (3.5,1.25);\n'
        '\\fill[mygray!60!blue] (1.8,1.1) -- (2.75,1.85) -- (3.7,1.1) -- cycle;\n'
        '\\draw[mydarkgray, line width=0.6pt] (1.8,1.1) -- (2.75,1.85) -- (3.7,1.1) -- cycle;\n'
        '\\fill[mydarkblue!50] (2.3,0.4) rectangle (2.7,0.85);\n'
        '\\fill[mydarkblue!50] (2.9,0.4) rectangle (3.3,0.85);\n'
        '\\fill[mylightbrown!80] (3.9,0.0) rectangle (5.2,1.15);\n'
        '\\fill[mybrown!80!black] (3.75,1.0) -- (4.55,1.65) -- (5.35,1.0) -- cycle;\n'
        '\\draw[mydarkgray, line width=0.6pt] (3.75,1.0) -- (4.55,1.65) -- (5.35,1.0) -- cycle;\n'
        '\\end{scope}\n'
        '\\draw[mydarkblue, line width=1.8pt] (0,7.55) -- (20,7.55);\n'
        '\\draw[mydarkblue, line width=1.8pt] (0,2.85) -- (20,2.85);\n'
        '\\draw[mydarkgray, line width=8pt] (7.8,2.85) -- (16.8,2.85);\n'
        '\\draw[mygray!65, line width=6pt] (7.8,2.85) -- (16.8,2.85);\n'
        '\\draw[white, line width=1.6pt, opacity=0.7] (7.8,2.92) -- (16.8,2.92);\n'
        '\\draw[mydarkgray, line width=4.5pt] (8.5,2.45) -- (16.1,2.45);\n'
        '\\draw[mygray!60, line width=3pt] (8.5,2.45) -- (16.1,2.45);\n'
        '\\foreach \\fx in {9.0,12.5,16.0} {\n'
        '\\draw[mydarkgray, line width=2pt] (\\fx,2.68) -- (\\fx,3.02);\n'
        '}\n'
        '\\coordinate (A) at (2.85,7.55);\n'
        '\\coordinate (H) at (2.85,2.85);\n'
        '\\coordinate (M) at (7.80,2.85);\n'
        '\\coordinate (B) at (16.80,2.85);\n'
        '\\draw[dashed, dash pattern=on 10pt off 7pt, line width=2.0pt, mydarkblue] (A) -- (H);\n'
        '\\draw[dashed, dash pattern=on 10pt off 7pt, line width=2.2pt, mydarkblue] (A) -- (M);\n'
        '\\draw[line width=1.8pt, mydarkblue] (2.85,3.45) -- (3.45,3.45) -- (3.45,2.85);\n'
        '\\draw[dotted, line width=1.8pt, mydarkblue] (H) -- (2.85,0.72);\n'
        '\\draw[dotted, line width=1.8pt, mydarkblue] (B) -- (16.80,0.72);\n'
        '\\draw[line width=1.8pt, mydarkblue] (2.85,0.72) -- (8.55,0.72);\n'
        '\\draw[line width=1.8pt, mydarkblue] (11.10,0.72) -- (16.80,0.72);\n'
        '\\draw[line width=1.8pt, mydarkblue] (2.85,0.48) -- (2.85,0.96);\n'
        '\\draw[line width=1.8pt, mydarkblue] (16.80,0.48) -- (16.80,0.96);\n'
        '\\foreach \\pt in {A,H,M,B} {\n'
        '\\fill[mydarkblue] (\\pt) circle (0.20);\n'
        '}\n'
        '\\node[fill=white,fill opacity=0.72,text opacity=1,inner sep=1.5pt,rounded corners=2pt,font=\\itshape\\bfseries\\fontsize{26}{28}\\selectfont, text=mydarkblue] at (2.85,8.18) {A};\n'
        '\\node[fill=white,fill opacity=0.72,text opacity=1,inner sep=2pt,rounded corners=2pt,font=\\bfseries\\fontsize{22}{24}\\selectfont, text=mydarkblue, anchor=west] at (3.65,8.15) {Trạm cấp nước};\n'
        '\\node[fill=white,fill opacity=0.72,text opacity=1,inner sep=2pt,rounded corners=2pt,font=\\bfseries\\fontsize{22}{24}\\selectfont, text=mydarkblue] at (1.55,5.15) {%s m};\n'
        '\\node[fill=mylightbrown,fill opacity=0.80,text opacity=1,inner sep=1.5pt,rounded corners=2pt,font=\\itshape\\bfseries\\fontsize{26}{28}\\selectfont, text=mydarkblue] at (2.30,2.22) {H};\n'
        '\\node[fill=mylightbrown,fill opacity=0.80,text opacity=1,inner sep=1.5pt,rounded corners=2pt,font=\\itshape\\bfseries\\fontsize{26}{28}\\selectfont, text=mydarkblue] at (7.80,2.15) {M};\n'
        '\\node[fill=white,fill opacity=0.72,text opacity=1,inner sep=1.5pt,rounded corners=2pt,font=\\itshape\\bfseries\\fontsize{26}{28}\\selectfont, text=mydarkblue] at (16.80,3.52) {B};\n'
        '\\node[fill=white,fill opacity=0.68,text opacity=1,inner sep=2pt,rounded corners=2pt,font=\\bfseries\\fontsize{22}{24}\\selectfont, text=mydarkblue, rotate=-43] at (5.80,5.55) {ống ngầm};\n'
        '\\node[fill=white,fill opacity=0.68,text opacity=1,inner sep=2pt,rounded corners=2pt,font=\\itshape\\bfseries\\fontsize{24}{26}\\selectfont, text=mydarkblue] at (14.15,5.35) {Sông Kỳ Cùng};\n'
        '\\node[fill=mylightbrown,fill opacity=0.85,text opacity=1,inner sep=2pt,rounded corners=2pt,font=\\bfseries\\fontsize{20}{22}\\selectfont, text=mydarkblue] at (12.25,1.88) {ống trên bờ};\n'
        '\\node[fill=mylightbrown,fill opacity=0.85,text opacity=1,inner sep=2pt,rounded corners=2pt,font=\\bfseries\\fontsize{20}{22}\\selectfont, text=mydarkblue, anchor=west] at (17.15,2.25) {Khu dân cư};\n'
        '\\node[fill=mylightbrown,inner sep=3pt,font=\\bfseries\\fontsize{24}{26}\\selectfont, text=mydarkblue] at (9.82,0.72) {%s m};\n'
        '\\end{tikzpicture}\n'
        '}\n'
        '\\end{center}'
        % (W, D)
    )

    noidungcauhoi = (
        'Một trạm cấp nước sạch đặt tại vị trí $A$ bên một bờ sông Kỳ Cùng (Lạng Sơn) trên đoạn sông thẳng có bề rộng $%s\\text{ m}$ (hình vẽ bên). '
        'Ở bờ bên kia (song song với bờ chứa $A$), một khu dân cư mới nằm tại vị trí $B$ cách hình chiếu vuông góc $H$ của $A$ trên bờ bên kia một khoảng $HB = %s\\text{ m}$. '
        'Để dẫn nước từ trạm $A$ đến khu dân cư $B$, đơn vị thi công đặt một đường ống ngầm qua sông từ $A$ đến điểm $M$ thuộc đoạn $HB$ (coi đường ống ngầm là đoạn thẳng $AM$), '
        'rồi từ $M$ đặt đường ống đi dọc theo bờ sông đến $B$. '
        'Biết chi phí lắp đặt mỗi mét đường ống ngầm dưới đáy sông là $%s$ triệu đồng và mỗi mét đường ống đi trên bờ là $%s$ triệu đồng. '
        'Hỏi tổng chi phí lắp đặt đường ống thấp nhất là bao nhiêu tỉ đồng?\n'
        '%s\n'
        % (W, D, c_sub, c_land, hinh_ve)
    )

    W_sq = W ** 2
    c_sub_sq = c_sub ** 2
    c_land_sq = c_land ** 2
    k_sq = k ** 2
    rhs_val = c_land_sq * W_sq

    loigiai = (
        'Đặt $HM = x\\text{ (m)}$, với $0 \\le x \\le %s$.\\\\\n'
        'Trong tam giác $AHM$ vuông tại $H$, ta có $AM = \\sqrt{AH^2 + HM^2} = \\sqrt{%s^2 + x^2} = \\sqrt{x^2 + %s}\\text{ (m)}$.\\\\\n'
        'Chiều dài đoạn ống đi trên bờ là $MB = HB - HM = %s - x\\text{ (m)}$.\\\\\n'
        'Tổng chi phí lắp đặt đường ống (tính theo triệu đồng) là:\n'
        '$$C(x) = %s\\sqrt{x^2 + %s} + %s(%s - x), \\quad x \\in [0; %s].$$\n'
        'Đạo hàm trên khoảng $(0; %s)$:\n'
        '$$C\'(x) = \\dfrac{%s x}{\\sqrt{x^2 + %s}} - %s.$$\n'
        'Giải $C\'(x) = 0 \\Leftrightarrow %s x = %s\\sqrt{x^2 + %s} \\Leftrightarrow %s x^2 = %s(x^2 + %s) '
        '\\Leftrightarrow %s x^2 = %s \\Leftrightarrow x = %s \\in [0; %s]$.\\\\\n'
        'Ta có $C\'(x) < 0$ với $x \\in (0; %s)$ và $C\'(x) > 0$ với $x \\in (%s; %s)$, nên $C(x)$ đạt giá trị nhỏ nhất trên $[0; %s]$ tại $x = %s$.\\\\\n'
        'Khi đó, chi phí thấp nhất là:\n'
        '$$\\begin{aligned}\n'
        'C(%s) &= %s\\sqrt{%s^2 + %s} + %s(%s - %s) \\\\\n'
        '&= %s \\cdot %s + %s \\cdot %s = %s + %s = %s\\text{ (triệu đồng)} = %s\\text{ (tỉ đồng)}.\n'
        '\\end{aligned}$$'
    ) % (
        D,
        W, W_sq,
        D,
        c_sub, W_sq, c_land, D, D,
        D,
        c_sub, W_sq, c_land,
        c_sub, c_land, W_sq, c_sub_sq, c_land_sq, W_sq, k_sq, rhs_val, x0, D,
        x0, x0, D, D, x0,
        x0, c_sub, x0, W_sq, c_land, D, x0, c_sub, AM0, c_land, MB0, cost_sub_x0, cost_land_x0, C_trieu, ans_str
    )

    dapan = ' \\shortans[0]{$%s$} ' % ans_str

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

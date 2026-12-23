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


def bt_dang50_p2_b2_c1_ds12(self):
    def fmt_frac_vi(fr):
        if fr.denominator == 1:
            return str(fr.numerator)
        val_dec = float(fr)
        s = ('%s' % round(val_dec, 4)).rstrip('0').rstrip('.')
        return s.replace('.', ',')

    def fmt_time_vi(fr_hours):
        total_min = int(fr_hours * 60)
        hh = total_min // 60
        mm = total_min % 60
        if mm == 0:
            return '%s giờ' % hh
        return '%s giờ %s phút' % (hh, mm)

    # Random các thông số hợp lý sao cho C(x) có hệ số nguyên đẹp, x_opt nguyên và thời gian giới hạn chẵn
    valid_configs = []
    for a_num in [4, 5, 6, 8]:
        for x_opt in [65, 70, 72, 75]:
            if (a_num * x_opt * x_opt) % 100 != 0:
                continue
            k = (a_num * x_opt * x_opt) // 100
            for S in [100, 120, 125, 140, 150, 160, 180]:
                if (a_num * S) % 100 != 0:
                    continue
                A_coef = (a_num * S) // 100
                B_coef = k * S
                for v_req in [75, 80, 84, 85]:
                    if not (x_opt + 5 <= v_req <= 85):
                        continue
                    if (60 * S) % v_req != 0:
                        continue
                    mins = (60 * S) // v_req
                    if mins % 5 != 0 or mins < 60 or mins > 150:
                        continue
                    C_req = Fraction(A_coef * v_req) + Fraction(B_coef, v_req)
                    if C_req.denominator not in (1, 2, 4, 5):
                        continue
                    valid_configs.append((a_num, k, S, A_coef, B_coef, x_opt, v_req, Fraction(S, v_req), C_req))

    a_num, k, S, A_coef, B_coef, x_opt, v_req, T_lim, C_req = random.choice(valid_configs)
    a_str = '0,0%s' % a_num
    C_opt = 2 * A_coef * x_opt  # Giá trị tại x = x_opt
    time_text = fmt_time_vi(T_lim)
    T_lim_str = fmt_frac_vi(T_lim) if T_lim.denominator in (1, 2, 4, 5) else ('\\dfrac{%s}{%s}' % (T_lim.numerator, T_lim.denominator))
    C_req_str = fmt_frac_vi(C_req)

    # Random trạng thái đúng/sai cho 4 ý (đảm bảo 1 <= số ý đúng <= 3)
    valid_tf = [
        (tf_a, tf_b, tf_c, tf_d)
        for tf_a in (True, False)
        for tf_b in (True, False)
        for tf_c in (True, False)
        for tf_d in (True, False)
        if 1 <= (int(tf_a) + int(tf_b) + int(tf_c) + int(tf_d)) <= 3
    ]
    tf_a, tf_b, tf_c, tf_d = random.choice(valid_tf)

    # Ý a): thời gian t(x)
    if tf_a:
        S_a = S
    else:
        S_a = S + random.choice([-20, -10, 10, 20])
    stmt_a = '%sThời gian xe chạy hết quãng đường từ xã Chi Lăng về Hà Nội là $t(x) = \\dfrac{%s}{x}$ (giờ)' % (
        '\\True ' if tf_a else '  ',
        S_a
    )

    # Ý b): chi phí C(x)
    if tf_b:
        A_b, B_b = A_coef, B_coef
    else:
        if random.choice([True, False]):
            A_b = A_coef
            B_b = B_coef + random.choice([-1200, 1200, 2400])
        else:
            A_b = A_coef + random.choice([-1, 1, 2])
            B_b = B_coef
    stmt_b = '%sChi phí vận hành (tính theo nghìn đồng) cho cả chuyến đi là $C(x) = %sx + \\dfrac{%s}{x}$' % (
        '\\True ' if tf_b else '  ',
        A_b, B_b
    )

    # Ý c): tính đồng biến với x > v_c
    if tf_c:
        v_c = random.choice([v for v in [x_opt, x_opt + 5, x_opt + 10] if v < 90])
    else:
        v_c = random.choice([v for v in [x_opt - 10, x_opt - 5, x_opt - 3] if v >= 62])
    stmt_c = '%sKhi tốc độ của xe lớn hơn $%s$ km/h thì chi phí vận hành $C(x)$ cho cả chuyến đi luôn tăng theo $x$' % (
        '\\True ' if tf_c else '  ',
        v_c
    )

    # Ý d): chi phí thấp nhất khi giới hạn thời gian
    if tf_d:
        C_d_str = C_req_str
    else:
        C_d_str = str(C_opt)
    stmt_d = '%sĐể kịp giao na tươi cho phiên chợ đầu mối buổi sáng, xe phải chạy hết quãng đường trong thời gian không quá %s; khi đó chi phí vận hành thấp nhất cho cả chuyến đi là $%s$ nghìn đồng' % (
        '\\True ' if tf_d else '  ',
        time_text, C_d_str
    )

    list_1 = [stmt_d, stmt_a, stmt_b, stmt_c]

    # Hình vẽ TikZ minh họa tuyến đường Chi Lăng - Hà Nội (quãng đường %s km được random khớp đề bài)
    hinh_ve = (
        '\\begin{center}\n'
        '\\scalebox{0.58}{\n'
        '\\begin{tikzpicture}[x=1cm,y=1cm,line cap=round,line join=round,>=stealth]\n'
        '\\definecolor{skyTop}{RGB}{125,204,242}\n'
        '\\definecolor{skyBottom}{RGB}{215,244,253}\n'
        '\\definecolor{cloudWhite}{RGB}{252,254,255}\n'
        '\\definecolor{mountainGreen}{RGB}{110,168,85}\n'
        '\\definecolor{mountainLight}{RGB}{145,198,98}\n'
        '\\definecolor{mountainDark}{RGB}{68,112,68}\n'
        '\\definecolor{rockLight}{RGB}{192,188,175}\n'
        '\\definecolor{rockShade}{RGB}{140,138,128}\n'
        '\\definecolor{fieldGreen}{RGB}{152,208,108}\n'
        '\\definecolor{fieldYellow}{RGB}{195,218,128}\n'
        '\\definecolor{roadGray}{RGB}{138,144,152}\n'
        '\\definecolor{roadDark}{RGB}{110,116,124}\n'
        '\\definecolor{laneWhite}{RGB}{245,248,250}\n'
        '\\definecolor{barrierGray}{RGB}{172,180,188}\n'
        '\\definecolor{barrierDark}{RGB}{125,134,142}\n'
        '\\definecolor{cityGray}{RGB}{165,182,195}\n'
        '\\definecolor{darkBlue}{RGB}{28,55,88}\n'
        '\\definecolor{navyBlue}{RGB}{22,45,76}\n'
        '\\definecolor{markerWhite}{RGB}{250,252,255}\n'
        '\\definecolor{truckBody}{RGB}{246,247,249}\n'
        '\\definecolor{truckShade}{RGB}{218,224,230}\n'
        '\\definecolor{truckWindow}{RGB}{175,210,230}\n'
        '\\definecolor{skin}{RGB}{238,195,165}\n'
        '\\path[use as bounding box] (0,0) rectangle (14.6,6.0);\n'
        '\\fill[white] (0,0) rectangle (14.6,6.0);\n'
        '\\shade[bottom color=skyBottom, top color=skyTop] (0,2.7) rectangle (14.6,6.0);\n'
        '\\begin{scope}[opacity=0.95]\n'
        '\\foreach \\x/\\y/\\s in {\n'
        '0.4/5.2/0.45, 0.9/5.3/0.35, 2.5/5.5/0.38, 2.9/5.4/0.30,\n'
        '5.0/4.4/0.48, 5.5/4.5/0.36, 7.2/4.8/0.40, 10.5/4.3/0.45,\n'
        '11.0/4.5/0.32, 12.8/4.9/0.50, 13.5/5.1/0.42, 14.2/4.9/0.55\n'
        '} {\n'
        '\\begin{scope}[shift={(\\x,\\y)}]\n'
        '\\fill[cloudWhite] (0,0) circle (\\s);\n'
        '\\fill[cloudWhite] (\\s*0.85,0.06) circle ({\\s*0.75});\n'
        '\\fill[cloudWhite] ({-\\s*0.7},-0.04) circle ({\\s*0.65});\n'
        '\\fill[cloudWhite] ({\\s*0.3},\\s*0.22) circle ({\\s*0.58});\n'
        '\\end{scope}\n'
        '}\n'
        '\\end{scope}\n'
        '\\fill[green!20!skyBottom!85!white]\n'
        '(3.8,2.9) .. controls (4.3,3.8) and (4.8,3.85) .. (5.3,3.1)\n'
        '.. controls (5.8,2.8) and (6.5,2.9) .. (7.2,3.1)\n'
        '.. controls (8.2,3.2) and (9.5,2.95) .. (10.5,3.0)\n'
        '-- (10.5,2.65) -- (3.8,2.65) -- cycle;\n'
        '\\begin{scope}\n'
        '\\fill[mountainDark!80!skyBottom]\n'
        '(-0.1,2.65) -- (-0.1,4.6) .. controls (0.2,4.9) and (0.5,4.9) .. (0.8,4.3)\n'
        '-- (1.1,2.65) -- cycle;\n'
        '\\fill[mountainDark]\n'
        '(0.4,2.65) -- (0.6,4.2) .. controls (0.8,5.1) and (1.2,5.6) .. (1.8,5.65)\n'
        '.. controls (2.4,5.7) and (2.8,5.1) .. (3.0,4.2) -- (3.2,2.65) -- cycle;\n'
        '\\fill[rockShade]\n'
        '(1.1,3.2) .. controls (1.25,4.3) and (1.35,5.0) .. (1.65,5.2)\n'
        '.. controls (1.85,4.9) and (1.95,4.2) .. (1.9,3.2) -- cycle;\n'
        '\\fill[rockLight]\n'
        '(1.65,5.2) .. controls (1.9,5.3) and (2.15,4.8) .. (2.25,3.6)\n'
        '.. controls (2.1,3.4) and (1.95,3.4) .. (1.9,3.2)\n'
        '.. controls (1.95,4.2) and (1.85,4.9) .. (1.65,5.2) -- cycle;\n'
        '\\fill[mountainGreen]\n'
        '(0.6,4.5) .. controls (0.9,5.4) and (1.3,5.65) .. (1.8,5.65)\n'
        '.. controls (2.3,5.65) and (2.7,5.2) .. (2.85,4.4)\n'
        '.. controls (2.6,4.6) and (2.3,4.5) .. (2.1,4.8)\n'
        '.. controls (1.8,5.1) and (1.4,4.9) .. (1.1,4.6) -- cycle;\n'
        '\\fill[mountainLight]\n'
        '(0.95,5.1) .. controls (1.2,5.55) and (1.6,5.68) .. (1.95,5.55)\n'
        '.. controls (2.2,5.45) and (2.3,5.2) .. (2.1,5.1)\n'
        '.. controls (1.8,5.25) and (1.3,5.25) .. (0.95,5.1) -- cycle;\n'
        '\\fill[mountainDark!90!white]\n'
        '(2.5,2.65) -- (2.7,3.9) .. controls (2.85,4.6) and (3.15,4.9) .. (3.55,4.85)\n'
        '.. controls (3.95,4.8) and (4.15,4.2) .. (4.2,3.4) -- (4.3,2.65) -- cycle;\n'
        '\\fill[rockLight!90!gray]\n'
        '(3.0,3.2) .. controls (3.15,4.0) and (3.25,4.45) .. (3.45,4.55)\n'
        '.. controls (3.65,4.4) and (3.7,3.9) .. (3.65,3.2) -- cycle;\n'
        '\\fill[mountainGreen]\n'
        '(2.65,4.1) .. controls (2.85,4.7) and (3.2,4.9) .. (3.55,4.85)\n'
        '.. controls (3.9,4.8) and (4.1,4.3) .. (4.15,3.9)\n'
        '.. controls (3.85,4.2) and (3.5,4.1) .. (3.2,4.25) -- cycle;\n'
        '\\foreach \\tx/\\ty/\\sc in {0.2/2.85/0.35, 0.7/2.82/0.30, 2.3/2.85/0.32, 3.3/2.82/0.25, 3.8/2.85/0.28} {\n'
        '\\fill[mountainDark] (\\tx,\\ty) circle (\\sc);\n'
        '\\fill[mountainGreen] (\\tx-0.06,\\ty+0.08) circle ({\\sc*0.75});\n'
        '\\fill[mountainLight] (\\tx-0.1,\\ty+0.15) circle ({\\sc*0.45});\n'
        '}\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(10.8,2.95)}]\n'
        '\\fill[cityGray!75!white] (0.0,0) rectangle (0.28,0.55);\n'
        '\\fill[cityGray!60!white] (0.32,0) rectangle (0.62,0.85);\n'
        '\\fill[cityGray!80!white] (0.68,0) rectangle (0.95,0.62);\n'
        '\\fill[cityGray!55!white] (1.02,0) rectangle (1.32,1.15);\n'
        '\\draw[cityGray!55!white,line width=0.9pt] (1.17,1.15) -- (1.17,1.32);\n'
        '\\fill[cityGray!70!white] (1.38,0) rectangle (1.72,0.48);\n'
        '\\fill[cityGray!65!white] (1.78,0) rectangle (2.12,0.78);\n'
        '\\fill[cityGray!78!white] (2.20,0) rectangle (2.50,0.45);\n'
        '\\fill[cityGray!62!white] (2.56,0) rectangle (2.85,0.70);\n'
        '\\fill[cityGray!85!white] (2.92,0) rectangle (3.20,0.52);\n'
        '\\end{scope}\n'
        '\\fill[fieldGreen] (0,2.65) rectangle (14.6,3.02);\n'
        '\\fill[fieldYellow,opacity=0.6] (0,2.78) rectangle (14.6,2.92);\n'
        '\\fill[barrierDark] (0,2.58) rectangle (14.6,2.74);\n'
        '\\foreach \\x in {0.2,0.6,...,14.4} {\n'
        '\\fill[barrierDark!80!black] (\\x,2.56) rectangle (\\x+0.07,2.78);\n'
        '}\n'
        '\\fill[barrierGray] (0,2.71) rectangle (14.6,2.80);\n'
        '\\draw[white,line width=0.6pt,opacity=0.7] (0,2.79) -- (14.6,2.79);\n'
        '\\draw[barrierDark,line width=0.6pt] (0,2.71) -- (14.6,2.71);\n'
        '\\fill[roadGray] (0,1.62) rectangle (14.6,2.58);\n'
        '\\fill[roadDark] (0,1.62) rectangle (14.6,1.72);\n'
        '\\draw[laneWhite,line width=1.6pt] (0,2.52) -- (14.6,2.52);\n'
        '\\draw[laneWhite,line width=1.8pt] (0,1.68) -- (14.6,1.68);\n'
        '\\draw[laneWhite,line width=1.6pt,dash pattern=on 0.5cm off 0.35cm] (0.1,2.10) -- (14.5,2.10);\n'
        '\\node[text=darkBlue,fill=white,fill opacity=0.75,text opacity=1,inner sep=1.5pt,rounded corners=2pt,font=\\bfseries\\fontsize{17}{19}\\selectfont] at (1.40,4.02) {Chi Lăng};\n'
        '\\node[text=darkBlue,fill=white,fill opacity=0.75,text opacity=1,inner sep=1.5pt,rounded corners=2pt,font=\\bfseries\\fontsize{11}{13}\\selectfont] at (1.40,3.58) {(Lạng Sơn)};\n'
        '\\node[text=darkBlue,fill=white,fill opacity=0.70,text opacity=1,inner sep=2pt,rounded corners=3pt,font=\\itshape\\bfseries\\fontsize{21}{23}\\selectfont] at (7.60,5.20) {(chủ yếu đi trên đường cao tốc)};\n'
        '\\node[text=darkBlue,fill=white,fill opacity=0.75,text opacity=1,inner sep=1.5pt,rounded corners=2pt,font=\\bfseries\\fontsize{17}{19}\\selectfont] at (13.20,3.75) {Hà Nội};\n'
        '\\node[text=darkBlue,fill=white,fill opacity=0.75,text opacity=1,inner sep=1.5pt,rounded corners=2pt,font=\\bfseries\\fontsize{20}{22}\\selectfont] at (9.45,2.75) {$x$ (km/h)};\n'
        '\\foreach \\mx/\\my in {1.40/2.40, 13.20/2.40} {\n'
        '\\begin{scope}[shift={(\\mx,\\my)}]\n'
        '\\fill[white] (0,0.42) circle (0.34);\n'
        '\\fill[white] (-0.28,0.28) -- (0.28,0.28) -- (0,-0.25) -- cycle;\n'
        '\\fill[navyBlue] (0,0.42) circle (0.28);\n'
        '\\fill[navyBlue] (-0.23,0.30) -- (0.23,0.30) -- (0,-0.16) -- cycle;\n'
        '\\fill[markerWhite] (0,0.42) circle (0.12);\n'
        '\\end{scope}\n'
        '}\n'
        '\\fill[white] (1.40,2.10) circle (0.17);\n'
        '\\fill[navyBlue] (1.40,2.10) circle (0.12);\n'
        '\\fill[white] (13.20,2.10) circle (0.17);\n'
        '\\fill[navyBlue] (13.20,2.10) circle (0.12);\n'
        '\\draw[navyBlue,line width=1.2pt,densely dotted] (1.40,1.90) -- (1.40,0.85);\n'
        '\\draw[navyBlue,line width=1.2pt,densely dotted] (13.20,1.90) -- (13.20,0.85);\n'
        '\\draw[darkBlue,line width=1.5pt] (1.40,0.68) -- (6.20,0.68);\n'
        '\\draw[darkBlue,line width=1.5pt] (8.40,0.68) -- (13.20,0.68);\n'
        '\\draw[darkBlue,line width=1.5pt] (1.40,0.48) -- (1.40,0.88);\n'
        '\\draw[darkBlue,line width=1.5pt] (13.20,0.48) -- (13.20,0.88);\n'
        '\\node[fill=white,inner sep=4pt,text=darkBlue,font=\\bfseries\\fontsize{26}{28}\\selectfont] at (7.30,0.68) {%s km};\n'
        '\\draw[white,line width=6.5pt,->] (7.90,2.10) -- (10.50,2.10);\n'
        '\\draw[darkBlue,line width=3.2pt,->] (7.90,2.10) -- (10.50,2.10);\n'
        '\\begin{scope}[shift={(4.90,2.05)}]\n'
        '\\fill[black,opacity=0.22] (1.35,-0.28) ellipse (1.35 and 0.08);\n'
        '\\fill[gray!35!black] (0.20,-0.02) rectangle (2.40,-0.16);\n'
        '\\fill[gray!55!black] (0.95,-0.02) rectangle (1.60,-0.20);\n'
        '\\fill[truckBody] (0.0,0.08) rectangle (1.78,1.22);\n'
        '\\fill[truckShade] (0.0,0.08) -- (1.78,0.08) -- (1.78,0.22) -- (0.0,0.22) -- cycle;\n'
        '\\draw[darkBlue!80,line width=1.0pt] (0.0,0.08) rectangle (1.78,1.22);\n'
        '\\draw[gray!60,line width=0.6pt] (0.08,1.14) -- (1.70,1.14);\n'
        '\\fill[truckBody]\n'
        '(1.86,0.04) -- (2.68,0.04) -- (2.68,0.52)\n'
        '.. controls (2.66,0.85) and (2.52,1.08) .. (2.32,1.14)\n'
        '-- (1.86,1.14) -- cycle;\n'
        '\\draw[darkBlue!80,line width=1.0pt]\n'
        '(1.86,0.04) -- (2.68,0.04) -- (2.68,0.52)\n'
        '.. controls (2.66,0.85) and (2.52,1.08) .. (2.32,1.14)\n'
        '-- (1.86,1.14) -- cycle;\n'
        '\\fill[truckWindow]\n'
        '(1.96,0.62) -- (2.45,0.62) -- (2.36,1.02) -- (1.96,1.02) -- cycle;\n'
        '\\draw[darkBlue!75,line width=0.8pt]\n'
        '(1.96,0.62) -- (2.45,0.62) -- (2.36,1.02) -- (1.96,1.02) -- cycle;\n'
        '\\begin{scope}[shift={(2.12,0.80)}]\n'
        '\\fill[blue!45!gray] (-0.12,-0.18) -- (0.10,-0.18) -- (0.05,-0.02) -- (-0.08,-0.02) -- cycle;\n'
        '\\fill[skin] (0.0,0.06) circle (0.09);\n'
        '\\fill[brown!35!black] (-0.03,0.12) arc (60:220:0.09 and 0.08) -- cycle;\n'
        '\\draw[skin,line width=1.2pt] (0.04,-0.08) -- (0.19,-0.06);\n'
        '\\end{scope}\n'
        '\\fill[orange!80!yellow] (2.58,0.22) rectangle (2.68,0.34);\n'
        '\\fill[gray!40!black] (2.62,0.04) rectangle (2.70,0.14);\n'
        '\\foreach \\wx in {0.62, 2.18} {\n'
        '\\fill[gray!25!black] (\\wx,-0.16) circle (0.22);\n'
        '\\fill[gray!75] (\\wx,-0.16) circle (0.12);\n'
        '\\fill[gray!40!black] (\\wx,-0.16) circle (0.05);\n'
        '\\draw[darkBlue!85,line width=0.7pt] (\\wx,-0.16) circle (0.22);\n'
        '}\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '}\n'
        '\\end{center}'
        % str(S)
    )

    noidungcauhoi = (
        'Một doanh nghiệp vận tải tại Lạng Sơn dùng xe tải chở na từ xã Chi Lăng về Hà Nội trên tuyến đường dài $%s$ km, '
        'chủ yếu đi trên cao tốc Bắc Giang - Lạng Sơn và cao tốc Hà Nội - Bắc Giang (tham khảo hình vẽ). '
        'Giả sử xe chạy với tốc độ không đổi $x$ (km/h), trong đó $60 \\le x \\le 90$ '
        '(theo quy định tốc độ tối thiểu trên đường cao tốc là $60$ km/h; tốc độ tối đa là $100$ km/h trên cao tốc Bắc Giang - Lạng Sơn và $90$ km/h trên đoạn từ Bắc Ninh về Hà Nội), '
        'bỏ qua thời gian dừng nghỉ và bốc dỡ hàng. '
        'Chi phí tính theo thời gian chạy xe (tiền công lái xe, khấu hao xe) là $%s$ nghìn đồng mỗi giờ, chi phí nhiên liệu trong mỗi giờ là $%sx^2$ (nghìn đồng).\n'
        '%s\n'
        % (str(S), str(k), a_str, hinh_ve)
    )

    if tf_c:
        kl_c = 'Do đó với $x \\in (%s; 90]$, ta có $C\'(x) > 0$ nên $C(x)$ đồng biến. Vậy c) đúng.' % v_c
    else:
        kl_c = 'Do đó trên khoảng $(%s; 90]$, $C(x)$ nghịch biến trên $(%s; %s)$ và đồng biến trên $(%s; 90]$. Vậy c) sai.' % (v_c, v_c, x_opt, x_opt)

    x_opt_sq = x_opt ** 2

    loigiai = (
        'a) Thời gian xe chạy hết quãng đường dài $%s$ km với tốc độ $x$ (km/h) là $t(x) = \\dfrac{%s}{x}$ (giờ). '
        'Vậy a) %s.\\\\\n'
        'b) Chi phí vận hành trong mỗi giờ là $%s + %sx^2$ (nghìn đồng), nên tổng chi phí vận hành cho cả chuyến đi là:\n'
        '$$C(x) = t(x) \\cdot (%s + %sx^2) = \\dfrac{%s}{x}(%s + %sx^2) = %sx + \\dfrac{%s}{x} \\text{ (nghìn đồng)}.$$\n'
        'Vậy b) %s.\\\\\n'
        'c) Xét hàm số $C(x) = %sx + \\dfrac{%s}{x}$ trên $[60; 90]$. '
        'Ta có $C\'(x) = %s - \\dfrac{%s}{x^2} = \\dfrac{%s x^2 - %s}{x^2}$.\\\\\n'
        'Giải $C\'(x) = 0 \\Leftrightarrow x^2 = %s \\Leftrightarrow x = %s$ (do $x \\in [60; 90]$).\\\\\n'
        'Suy ra $C\'(x) < 0$ khi $x \\in [60; %s)$ và $C\'(x) > 0$ khi $x \\in (%s; 90]$.\\\\\n'
        '%s\\\\\n'
        'd) Để thời gian chạy xe không quá %s $= %s$ giờ, ta cần $t(x) = \\dfrac{%s}{x} \\le %s \\Leftrightarrow x \\ge %s$ (km/h).\\\\\n'
        'Kết hợp điều kiện $60 \\le x \\le 90$, ta có $x \\in [%s; 90]$.\\\\\n'
        'Vì $C\'(x) > 0$ với mọi $x \\in [%s; 90]$ nên hàm số $C(x)$ đồng biến trên $[%s; 90]$.\\\\\n'
        'Do đó giá trị nhỏ nhất của $C(x)$ trên $[%s; 90]$ là:\n'
        '$$\\min_{[%s; 90]} C(x) = C(%s) = %s \\cdot %s + \\dfrac{%s}{%s} = %s \\text{ (nghìn đồng)}.$$\n'
        'Vậy d) %s.'
    ) % (
        S, S,
        'đúng' if tf_a else 'sai',
        k, a_str,
        k, a_str, S, k, a_str, A_coef, B_coef,
        'đúng' if tf_b else 'sai',
        A_coef, B_coef,
        A_coef, B_coef, A_coef, B_coef,
        x_opt_sq, x_opt,
        x_opt, x_opt,
        kl_c,
        time_text, T_lim_str,
        S, T_lim_str, v_req,
        v_req,
        v_req, v_req,
        v_req,
        v_req, v_req, A_coef, v_req, B_coef, v_req, C_req_str,
        'đúng' if tf_d else 'sai'
    )

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) +
        '\\choiceTFn \n'
        '{' + str(list_1[1]) + '}\n'
        '{' + str(list_1[2]) + '}\n'
        '{' + str(list_1[3]) + '}\n'
        '{' + str(list_1[0]) + '}\n'
        '\\loigiai{' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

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


def bt_dang81_p2_b3_c1_hh12(self):
    # Random tham số bán kính đáy đường tròn ngoại tiếp tam giác đều r = 2k, chiều cao h, hệ số tỷ lệ trọng lượng s
    while True:
        k = random.choice([1, 2, 3, 4])
        h = random.choice([6, 8, 9, 10, 12, 14, 15, 16, 18])
        sq_val = 4 * k * k + h * h
        if math.isqrt(sq_val) ** 2 != sq_val:
            break

    s = random.choice([1, 1, 2, 3])
    W = 3 * s * h

    # Tọa độ các điểm: A(0; 2k; 0), B(-k*sqrt(3); -k; 0), C(k*sqrt(3); -k; 0), P(0; 0; h)
    yA = 2 * k
    Bx_tex = latex(-k * sqrt(3))
    By_tex = -k
    Cx_tex = latex(k * sqrt(3))
    Cy_tex = -k

    # Các đại lượng chính xác
    leg_len = sp.sqrt(sq_val)
    leg_len_tex = latex(leg_len)

    side_len = 2 * k * sp.sqrt(3)
    side_len_tex = latex(side_len)

    force_mag = s * leg_len
    force_mag_tex = latex(force_mag)
    naive_force = s * h  # W / 3

    # Chọn tổ hợp Đúng/Sai sao cho 1 <= count_true <= 3
    valid_patterns = [
        (t1, t2, t3, t4)
        for t1 in (True, False)
        for t2 in (True, False)
        for t3 in (True, False)
        for t4 in (True, False)
        if 1 <= (t1 + t2 + t3 + t4) <= 3
    ]
    is_a, is_b, is_c, is_d = random.choice(valid_patterns)

    # Ý a) Chiều dài mỗi chân giá đỡ
    wrong_leg = random.choice([
        sp.sqrt(k * k + h * h),
        sp.sqrt(3 * k * k + h * h),
        sp.sqrt(sq_val + 4),
    ])
    while wrong_leg == leg_len:
        wrong_leg = sp.sqrt(sq_val + 8)
    if is_a:
        stmt_a = "\\True Chiều dài mỗi chân của giá đỡ đều bằng $%s\\text{ dm}$" % leg_len_tex
        kl_a = "đúng"
    else:
        stmt_a = "Chiều dài mỗi chân của giá đỡ đều bằng $%s\\text{ dm}$" % latex(wrong_leg)
        kl_a = "sai"

    # Ý b) Khoảng cách giữa A và B (hoặc B và C, C và A)
    pair_name = random.choice(["A$ và $B", "B$ và $C", "C$ và $A"])
    wrong_side = random.choice([2 * k * sp.sqrt(2), k * sp.sqrt(3), sp.Integer(4 * k)])
    if is_b:
        stmt_b = "\\True Khoảng cách giữa $%s$ bằng $%s\\text{ dm}$" % (pair_name, side_len_tex)
        kl_b = "đúng"
    else:
        stmt_b = "Khoảng cách giữa $%s$ bằng $%s\\text{ dm}$" % (pair_name, latex(wrong_side))
        kl_b = "sai"

    # Ý c) Tính chất tam giác ABC
    if is_c:
        stmt_c = "\\True Tam giác $ABC$ là tam giác đều"
        kl_c = "đúng"
    else:
        stmt_c = "Tam giác $ABC$ là tam giác vuông"
        kl_c = "sai"

    # Ý d) Độ lớn lực tác động dọc theo một chân
    leg_name = random.choice(["PA", "PB", "PC"])
    if is_d:
        stmt_d = (
            "\\True Giả sử lực do máy quay phim tác động lên giá đỡ phân bố đều dọc theo ba chân giá đỡ. "
            "Độ lớn của lực tác động dọc theo chân $%s$ bằng $%s\\text{ N}$"
        ) % (leg_name, force_mag_tex)
        kl_d = "đúng"
    else:
        stmt_d = (
            "Giả sử lực do máy quay phim tác động lên giá đỡ phân bố đều dọc theo ba chân giá đỡ. "
            "Độ lớn của lực tác động dọc theo chân $%s$ bằng $%s\\text{ N}$"
        ) % (leg_name, naive_force)
        kl_d = "sai"

    # Hình vẽ TikZ: giữ cố định tọa độ, sửa ký hiệu thành \overrightarrow{F_1}, \overrightarrow{F_2}, \overrightarrow{F_3}
    # và vẽ thêm mũi tên chỉ hướng véc tơ lực từ P dọc xuống ba chân PA, PB, PC
    tikz_hinh = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (O) at (0,0);\n"
        "\\coordinate (A) at (2.13,-0.49);\n"
        "\\coordinate (B) at (-2.13,-0.49);\n"
        "\\coordinate (C) at (0,0.85);\n"
        "\\coordinate (P) at (0,3.2);\n"
        "\\filldraw[fill=black!12, draw=black, line width=1pt] (-4.2,-1.35)--(2.8,-1.35)--(4.2,1.35)--(-2.8,1.35)--cycle;\n"
        "\\draw[line width=1pt, dashed] (0,0) ellipse (2.6 and 0.85);\n"
        "\\draw[line width=1pt] (P)--(A);\n"
        "\\draw[line width=1pt] (P)--(B);\n"
        "\\draw[line width=1pt] (P)--(C);\n"
        "\\draw[line width=1.4pt, ->] (P)--(1.17,1.17) node[above right] {$\\overrightarrow{F_1}$};\n"
        "\\draw[line width=1.4pt, ->] (P)--(-1.17,1.17) node[above left] {$\\overrightarrow{F_2}$};\n"
        "\\draw[line width=1.4pt, ->] (P)--(0,1.91) node[right] {$\\overrightarrow{F_3}$};\n"
        "\\fill[black] (0,3.2)--(-0.28,3.6)--(0.28,3.6)--cycle;\n"
        "\\fill[black, rounded corners=2pt] (-0.85,3.6) rectangle (0.85,4.55);\n"
        "\\fill[white] (-0.65,4.22) rectangle (0.58,4.38);\n"
        "\\fill[black] (-0.85,3.85)--(-1.3,3.62)--(-1.3,4.48)--(-0.85,4.25)--cycle;\n"
        "\\draw[black, line width=2.8pt] (-0.65,4.55)--(-0.65,4.82)--(0.62,4.82);\n"
        "\\fill (O) circle (1.2pt);\n"
        "\\fill (A) circle (1.5pt) node[below right] {$A$};\n"
        "\\fill (B) circle (1.5pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1.5pt) node[below right] {$C$};\n"
        "\\fill (P) circle (1.2pt) node[left=4pt] {$P$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}\n"
    )

    noidungcauhoi = (
        "Trong không gian $Oxyz$ với đơn vị trên mỗi trục là $\\text{dm}$, một giá đỡ có ba chân tiếp xúc với mặt đất "
        "lần lượt tại các điểm $A(0; %s; 0)$, $B(%s; %s; 0)$ và $C(%s; %s; 0)$, ba chân đồng quy tại điểm "
        "$P(0; 0; %s)$. Đặt một máy quay phim có trọng lượng $%s\\text{ N}$ lên $P$ (tham khảo hình vẽ kèm theo).\n"
        "%s"
    ) % (yA, Bx_tex, By_tex, Cx_tex, Cy_tex, h, W, tikz_hinh)

    ab2_val = 12 * k * k
    if s == 1:
        m_tex = "1"
        F_calc_tex = leg_len_tex
    else:
        m_tex = str(s)
        F_calc_tex = "%s \\cdot %s = %s" % (s, leg_len_tex, force_mag_tex)

    loigiai = (
        "a) Ta có $\\overrightarrow{PA} = (0; %s; -%s)$, $\\overrightarrow{PB} = (%s; %s; -%s)$, "
        "$\\overrightarrow{PC} = (%s; %s; -%s)$.\\\\ \n"
        "Chiều dài mỗi chân của giá đỡ là:\n"
        "$PA = PB = PC = \\sqrt{0^2 + (%s)^2 + (-%s)^2} = \\sqrt{%s} = %s\\text{ (dm)}$. Vậy mệnh đề a) %s.\\\\ \n"
        "b) Ta có $AB = \\sqrt{(%s - 0)^2 + (%s - %s)^2 + 0^2} = \\sqrt{%s} = %s\\text{ (dm)}$.\\\\ \n"
        "Tương tự $BC = CA = %s\\text{ (dm)}$. Vậy mệnh đề b) %s.\\\\ \n"
        "c) Vì $AB = BC = CA = %s\\text{ (dm)}$ nên tam giác $ABC$ là tam giác đều. Vậy mệnh đề c) %s.\\\\ \n"
        "d) Trọng lực tác dụng lên máy quay phim là $\\overrightarrow{P} = (0; 0; -%s)$.\\\\ \n"
        "Vì lực tác động phân bố đều dọc theo ba chân giá đỡ nên "
        "$\\overrightarrow{F_1} = m\\overrightarrow{PA}$, $\\overrightarrow{F_2} = m\\overrightarrow{PB}$, $\\overrightarrow{F_3} = m\\overrightarrow{PC}$ (với $m > 0$) và $\\overrightarrow{F_1} + \\overrightarrow{F_2} + \\overrightarrow{F_3} = \\overrightarrow{P}$.\\\\ \n"
        "Ta có $\\overrightarrow{PA} + \\overrightarrow{PB} + \\overrightarrow{PC} = (0; 0; -%s)$, suy ra:\n"
        "$m(0; 0; -%s) = (0; 0; -%s) \\Rightarrow -%sm = -%s \\Rightarrow m = %s$.\\\\ \n"
        "Do đó độ lớn của lực tác động dọc theo chân $%s$ là:\n"
        "$|\\overrightarrow{F}| = m \\cdot PA = %s\\text{ (N)}$. Vậy mệnh đề d) %s."
    ) % (
        yA, h, Bx_tex, By_tex, h, Cx_tex, Cy_tex, h,
        yA, h, sq_val, leg_len_tex, kl_a,
        Bx_tex, By_tex, yA, ab2_val, side_len_tex,
        side_len_tex, kl_b,
        side_len_tex, kl_c,
        W,
        3 * h, 3 * h, W, 3 * h, W, m_tex,
        leg_name, F_calc_tex, kl_d,
    )

    # Giữ thứ tự a, b, c, d khớp 1, 2, 3, 0 trong \choiceTFn
    list_1 = [stmt_d, stmt_a, stmt_b, stmt_c]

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

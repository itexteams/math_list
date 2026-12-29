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


def bt_dang3_p3_b1_c1_hh11(self):
    # Dạng: (m, n, "Nội dung câu hỏi mô tả G", "Lý do trong lời giải") tương ứng với SG/SE = m/n
    # Chọn các cặp (m, n) sao cho k = n / (2m - n) luôn là số nguyên hoặc số thập phân hữu hạn (tối đa 4 ký tự)
    configs = [
        (2, 3, "$G$ là trọng tâm của tam giác $SAB$", "($G$ là trọng tâm của tam giác $SAB$)"),
        (3, 4, "$G$ là điểm trên trung tuyến kẻ từ $S$ của tam giác $SAB$ sao cho $\\dfrac{SG}{SE}=\\dfrac{3}{4}$ (với $E$ là trung điểm của $AB$)", "(giả thiết)"),
        (3, 5, "$G$ là điểm trên trung tuyến kẻ từ $S$ của tam giác $SAB$ sao cho $\\dfrac{SG}{SE}=\\dfrac{3}{5}$ (với $E$ là trung điểm của $AB$)", "(giả thiết)"),
        (4, 7, "$G$ là điểm trên trung tuyến kẻ từ $S$ của tam giác $SAB$ sao cho $\\dfrac{SG}{SE}=\\dfrac{4}{7}$ (với $E$ là trung điểm của $AB$)", "(giả thiết)"),
        (5, 6, "$G$ là điểm trên trung tuyến kẻ từ $S$ của tam giác $SAB$ sao cho $\\dfrac{SG}{SE}=\\dfrac{5}{6}$ (với $E$ là trung điểm của $AB$)", "(giả thiết)"),
        (5, 8, "$G$ là điểm trên trung tuyến kẻ từ $S$ của tam giác $SAB$ sao cho $\\dfrac{SG}{SE}=\\dfrac{5}{8}$ (với $E$ là trung điểm của $AB$)", "(giả thiết)"),
        (6, 7, "$G$ là điểm trên trung tuyến kẻ từ $S$ của tam giác $SAB$ sao cho $\\dfrac{SG}{SE}=\\dfrac{6}{7}$ (với $E$ là trung điểm của $AB$)", "(giả thiết)"),
        (7, 9, "$G$ là điểm trên trung tuyến kẻ từ $S$ của tam giác $SAB$ sao cho $\\dfrac{SG}{SE}=\\dfrac{7}{9}$ (với $E$ là trung điểm của $AB$)", "(giả thiết)"),
        (7, 10, "$G$ là điểm trên trung tuyến kẻ từ $S$ của tam giác $SAB$ sao cho $\\dfrac{SG}{SE}=\\dfrac{7}{10}$ (với $E$ là trung điểm của $AB$)", "(giả thiết)")
    ]

    m, n, text_G, reason_G = random.choice(configs)

    # Tính giá trị k = n / (2m - n)
    k_val = Rational(n, 2*m - n)
    if k_val.q == 1:
        k_ans = str(k_val.p)
        k_ket_luan = latex(k_val)
    else:
        dec_val = (Decimal(k_val.p) / Decimal(k_val.q)).normalize()
        k_ans = format(dec_val, 'f').replace('.', ',')
        k_ket_luan = '%s = %s' % (latex(k_val), k_ans)

    # Câu hỏi
    noidungcauhoi = (
        'Cho hình chóp $S.ABCD$, trong đó $ABCD$ là một hình thang với đáy $AB$ và $CD$. '
        'Gọi $I$ và $J$ lần lượt là trung điểm của $AD$ và $BC$, %s. '
        'Gọi $d$ là giao tuyến của hai mặt phẳng $(SAB)$ và $(GIJ)$. '
        'Biết $d$ cắt $SA$ tại $M$ và cắt $SB$ tại $N$. '
        'Để tứ giác $MNJI$ là hình bình hành thì $AB = kCD$. Giá trị của $k$ bằng bao nhiêu? \n'
        % (text_G)
    )

    # Tránh lặp bước "AB = kCD <=> AB = kCD" khi 2m - n == 1
    if (2*m - n) == 1:
        buoc_giai_AB = '\\Leftrightarrow AB = %s CD' % latex(k_val)
    else:
        buoc_giai_AB = '\\Leftrightarrow %s AB = %s CD \\Leftrightarrow AB = %s CD' % (2*m - n, latex(n), latex(k_val))

    # Nội dung lời giải
    loigiai = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (6,0);\n'
        '\\coordinate (D) at (1,-2);\n'
        '\\coordinate (C) at (4,-2);\n'
        '\\coordinate (S) at (2,3);\n'
        '\\coordinate (E) at (3,0);\n'
        '\\coordinate (I) at (0.5,-1);\n'
        '\\coordinate (J) at (5,-1);\n'
        '\\coordinate (M) at (0.67,1);\n'
        '\\coordinate (N) at (4.67,1);\n'
        '\\coordinate (G) at (2.67,1);\n'
        '\\draw[line width=1pt] (A) -- (D) -- (C) -- (B);\n'
        '\\draw[line width=1pt] (S) -- (A) (S) -- (D) (S) -- (C) (S) -- (B);\n'
        '\\draw[line width=1pt] (I) -- (M) (J) -- (N);\n'
        '\\draw[line width=1pt, dashed] (A) -- (B) (I) -- (J) (M) -- (N) (S) -- (E);\n'
        '\\fill (A) circle (1pt) node[left] {$A$};\n'
        '\\fill (B) circle (1pt) node[right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (S) circle (1pt) node[above] {$S$};\n'
        '\\fill (I) circle (1pt) node[left] {$I$};\n'
        '\\fill (J) circle (1pt) node[right] {$J$};\n'
        '\\fill (M) circle (1pt) node[left] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (G) circle (1pt) node[above right] {$G$};\n'
        '\\fill (E) circle (1pt) node[below] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}\n'
        '- Tìm giao tuyến $d$ của $(SAB)$ và $(GIJ)$:\\\\ \n'
        'Dễ thấy $G \\in (SAB) \\cap (GIJ) \\Rightarrow G \\in d$ với $d = (SAB) \\cap (GIJ)$.\\\\ \n'
        '$IJ$ là đường trung bình của hình thang $ABCD$ nên $IJ // AB$.\\\\ \n'
        'Ta có: $\\begin{cases} d = (SAB) \\cap (GIJ) \\\\ AB // IJ \\\\ AB \\subset (SAB), IJ \\subset (GIJ) \\end{cases} \\Rightarrow d // AB // IJ$.\\\\ \n'
        'Vậy giao tuyến $d$ của hai mặt phẳng $(SAB)$ và $(GIJ)$ là đường thẳng $d$ qua $G$ và song song với đường thẳng $AB$.\\\\ \n'
        '- Tìm điều kiện của $AB$ và $CD$ để $MNJI$ là hình bình hành: Gọi $E$ là trung điểm của $AB$.\\\\ \n'
        'Ta có: $MN // IJ$, nên $MNJI$ là hình bình hành khi và chỉ khi $MN = IJ$. (1)\\\\ \n'
        'Vì $MG // AE \\Rightarrow \\dfrac{SM}{SA} = \\dfrac{SG}{SE} = \\dfrac{%s}{%s}$ %s.\\\\ \n'
        'Vì $MN // AB \\Rightarrow \\dfrac{MN}{AB} = \\dfrac{SM}{SA} = \\dfrac{%s}{%s} \\Rightarrow MN = \\dfrac{%s}{%s} AB$. (2)\\\\ \n'
        'Vì $IJ$ là đường trung bình của hình thang $ABCD$ nên $IJ = \\dfrac{AB + CD}{2}$. (3)\\\\ \n'
        'Từ (1), (2), (3), ta có:\\\\ \n'
        '$\\dfrac{%s}{%s} AB = \\dfrac{AB + CD}{2} \\Leftrightarrow %s AB = %s AB + %s CD %s$.\\\\ \n'
        'Suy ra với hình chóp ban đầu có $AB = %s CD$ thì $MNJI$ là hình bình hành.\\\\ \n'
        'Vậy $k = %s$.'
        % (latex(m), latex(n), reason_G,
           latex(m), latex(n), latex(m), latex(n),
           latex(m), latex(n), latex(2*m), latex(n), latex(n), buoc_giai_AB,
           latex(k_val), k_ket_luan)
    )

    # Đáp án trả lời ngắn đúng định dạng số nguyên hoặc số thập phân
    dapan = ' \\shortans[0]{$%s$} ' % (k_ans)

    # Xuất câu hỏi theo chuẩn dang1_p3_b1_c1_ds12.py
    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n'
               + str(loigiai) + '}\n'
               '\\end{ex}\n \\end{minipage} \n\n').replace('\\frac', '\\dfrac')
    return content


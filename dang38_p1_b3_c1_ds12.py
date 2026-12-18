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


def bt_dang38_p1_b3_c1_ds12(self):
    # Random nhãn tiệm cận đứng tcd > 0 và tiệm cận ngang tcn > tcd
    tcd = randint(1, 5)
    tcn = tcd + randint(1, 4)
    tc_type = random.choice(['tcd', 'tcn'])

    # Giữ cố định tọa độ hình vẽ TikZ đúng 100% hình dạng ảnh mẫu (y = (2x - 1)/(x - 1))
    hinh_ve = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (1,0);\n'
        '\\coordinate (B) at (0,2);\n'
        '\\draw[line width=1pt, ->] (-1.8,0)--(3.8,0) node[above] {$x$};\n'
        '\\draw[line width=1pt, ->] (0,-0.8)--(0,4.5) node[right] {$y$};\n'
        '\\draw[line width=1pt, dashed] (1,-0.6)--(1,4.3);\n'
        '\\draw[line width=1pt, dashed] (-1.6,2)--(3.6,2);\n'
        '\\draw[line width=1pt, smooth, samples=200, domain=-1.6:0.62] plot (\\x,{(2*(\\x)-1)/((\\x)-1)});\n'
        '\\draw[line width=1pt, smooth, samples=200, domain=1.45:3.6] plot (\\x,{(2*(\\x)-1)/((\\x)-1)});\n'
        '\\fill (O) circle (1pt) node[above left] {$O$};\n'
        '\\fill (A) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (B) circle (1pt) node[above left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (str(tcd), str(tcn))
    )

    if tc_type == 'tcd':
        cau_hoi_cuoi = 'Đường tiệm cận đứng của đồ thị hàm số đã cho có phương trình là'
        da_d = '\\True $x=%s$' % str(tcd)
        da_s1 = '$x=%s$' % str(tcn)
        da_s2 = '$y=%s$' % str(tcn)
        da_s3 = '$y=%s$' % str(tcd)
        loigiai = (
            'Dựa vào đồ thị hàm số, ta thấy đường thẳng đứng đi qua điểm $(%s;0)$ trên trục $Ox$ và song song với trục $Oy$ là đường tiệm cận đứng (vì khi $x \\to %s^+$, $y \\to +\\infty$ và khi $x \\to %s^-$, $y \\to -\\infty$).\\\\\n'
            'Vậy phương trình đường tiệm cận đứng của đồ thị hàm số đã cho là $x=%s$.'
            % (str(tcd), str(tcd), str(tcd), str(tcd))
        )
    else:
        cau_hoi_cuoi = 'Đường tiệm cận ngang của đồ thị hàm số đã cho có phương trình là'
        da_d = '\\True $y=%s$' % str(tcn)
        da_s1 = '$y=%s$' % str(tcd)
        da_s2 = '$x=%s$' % str(tcd)
        da_s3 = '$x=%s$' % str(tcn)
        loigiai = (
            'Dựa vào đồ thị hàm số, ta thấy đường thẳng nằm ngang đi qua điểm $(0;%s)$ trên trục $Oy$ và song song với trục $Ox$ là đường tiệm cận ngang (vì khi $x \\to +\\infty$ hoặc $x \\to -\\infty$, giá trị $y$ đều tiến dần tới $%s$).\\\\\n'
            'Vậy phương trình đường tiệm cận ngang của đồ thị hàm số đã cho là $y=%s$.'
            % (str(tcn), str(tcn), str(tcn))
        )

    # Nội dung câu hỏi
    noidungcauhoi = (
        'Cho hàm số $y=\\dfrac{ax+b}{cx+d}$ ($c \\ne 0, ad-bc \\ne 0$) có đồ thị như hình vẽ. %s\n'
        '%s\n'
        % (cau_hoi_cuoi, hinh_ve)
    )

    list_1 = [da_d, da_s1, da_s2, da_s3]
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

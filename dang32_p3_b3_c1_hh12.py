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


def bt_dang32_p3_b3_c1_hh12(self):
    s = random.choice([2, 3, 4, 5, 6, 8, 9, 10, 12])
    alpha = random.choice([30, 60])

    half_s = sp.Rational(s, 2)
    oc_sym = sp.simplify(half_s * sp.sqrt(3))
    tan_sym = sp.Rational(1, 1) / sp.sqrt(3) if alpha == 30 else sp.sqrt(3)
    h_sym = sp.simplify(half_s * tan_sym)
    sum_abc = sp.simplify(oc_sym + h_sym)
    T_sym = sp.simplify(sp.sqrt(3) * sum_abc)
    T_val = int(T_sym)

    half_s_tex = sp.latex(half_s)
    neg_half_s_tex = sp.latex(-half_s)
    oc_tex = sp.latex(oc_sym)
    tan_tex = sp.latex(sp.simplify(tan_sym))
    h_tex = sp.latex(h_sym)
    sum_tex = sp.latex(sum_abc)

    noidungcauhoi = (
        'Cho lăng trụ tam giác $ABC.A\'B\'C\'$ có đáy là tam giác đều cạnh bằng $%s$, góc giữa cạnh bên và mặt đáy bằng $%s^\\circ$. '
        'Hình chiếu vuông góc của $A\'$ lên mặt đáy $(ABC)$ trùng với trung điểm $O$ của cạnh $AB$. '
        'Xét hệ trục tọa độ $Oxyz$ với các tia $Ox, Oy, Oz$ lần lượt trùng với các tia $OB, OC, OA\'$. '
        'Gọi $\\overrightarrow{BC\'} = (a; b; c)$, tính giá trị của biểu thức $T = \\sqrt{3}(a + b + c)$.'
    ) % (s, alpha)

    loigiai = (
        'Vì tam giác $ABC$ đều cạnh $%s$ và $O$ là trung điểm của $AB$ nên $OA = OB = %s$ và $OC = %s$.\\\\ \n'
        'Trong hệ trục tọa độ $Oxyz$, ta có $A\\left(%s; 0; 0\\right)$, $B\\left(%s; 0; 0\\right)$ và $C\\left(0; %s; 0\\right)$.\\\\ \n'
        'Do $A\'O \\perp (ABC)$ nên góc giữa cạnh bên $AA\'$ và mặt đáy $(ABC)$ là $\\widehat{A\'AO} = %s^\\circ$.\\\\ \n'
        'Trong tam giác $A\'OA$ vuông tại $O$, ta có $OA\' = OA \\cdot \\tan %s^\\circ = %s \\cdot %s = %s \\Rightarrow A\'\\left(0; 0; %s\\right)$.\\\\ \n'
        'Vì $AA\'C\'C$ là hình bình hành nên $\\overrightarrow{CC\'} = \\overrightarrow{AA\'} = \\left(%s; 0; %s\\right)$, suy ra $C\'\\left(%s; %s; %s\\right)$.\\\\ \n'
        'Do đó $\\overrightarrow{BC\'} = \\left(0; %s; %s\\right)$, suy ra $a = 0$, $b = %s$, $c = %s$.\\\\ \n'
        'Vậy $T = \\sqrt{3}(a + b + c) = \\sqrt{3}\\left(%s + %s\\right) = \\sqrt{3} \\cdot %s = %s$.'
    ) % (
        s, half_s_tex, oc_tex,
        neg_half_s_tex, half_s_tex, oc_tex,
        alpha,
        alpha, half_s_tex, tan_tex, h_tex, h_tex,
        half_s_tex, h_tex, half_s_tex, oc_tex, h_tex,
        oc_tex, h_tex, oc_tex, h_tex,
        oc_tex, h_tex, sum_tex, T_val
    )

    dapan = ' \\shortans[0]{$%s$} ' % T_val
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    ).replace('\\frac', '\\dfrac')
    return content

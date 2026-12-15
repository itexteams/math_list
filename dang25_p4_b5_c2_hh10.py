import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational
import random
import math
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from decimal import Decimal, ROUND_HALF_UP


def bt_dang25_p4_b5_c2_hh10(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        # Random 4 tên điểm phân biệt cho trạm bơm, hai bồn hoa và cổng
        chu_cai = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'M', 'N', 'P', 'Q', 'R', 'S', 'T', 'U', 'V']
        ptA, ptB, ptC, ptM = random.sample(chu_cai, 4)
    
        # Random tọa độ trạm bơm A, hai bồn hoa B, C và đảm bảo tọa độ cổng M nguyên dương
        # Đồng thời kiểm tra tỉ lệ vẽ TikZ để trạm bơm di chuyển ngẫu nhiên và bố cục luôn đẹp
        while True:
            xA = randint(1, 5)
            yA = randint(1, 4)
            u1 = randint(4, 7)
            u2 = randint(2, 5)
            xB = xA + u1
            yB = yA + u2
    
            v1 = randint(1, 4)
            v2 = randint(4, 7)
            xC = xA + v1
            yC = yA + v2
    
            dot_check = u1 * v1 + u2 * v2
            norm_AB_check = u1**2 + u2**2
    
            # Điều kiện để góc nhọn, chân đường vuông góc H nằm gọn trong đoạn AB và phân biệt hướng rõ ràng
            if u1 * v2 - u2 * v1 > 5 and 0.2 * norm_AB_check < dot_check < 0.85 * norm_AB_check:
                # Kiểm tra tọa độ cổng M(xM; 0) sao cho CM vuông góc AB:
                # u1*(xM - xC) + u2*(0 - yC) = 0  <=>  xM = xC + (u2 * yC) / u1
                if (u2 * yC) % u1 == 0:
                    xM = xC + (u2 * yC) // u1
                    if xB - 2 <= xM <= xB + 2 and xM != xC:
                        # Quy đổi tọa độ bài toán sang hệ tọa độ vẽ TikZ đồng tỉ lệ (giữ nguyên góc và vuông góc)
                        max_x = max(xB, xC, xM)
                        max_y = max(yB, yC)
                        scale_plot = min(7.6 / max_x, 5.4 / max_y)
                        Ax, Ay = xA * scale_plot, yA * scale_plot
                        Bx, By = xB * scale_plot, yB * scale_plot
                        Cx, Cy = xC * scale_plot, yC * scale_plot
                        Mx = xM * scale_plot
    
                        # Đảm bảo máy bơm không đè trục Oy/Ox và hai bồn hoa, cổng tách biệt rõ ràng
                        if Ax >= 0.92 and Ay >= 0.85 and By >= 2.0 and (Bx - Cx) >= 1.8 and (Cy - By) >= 0.4:
                            break
    
        # Tính toán các vectơ và tích vô hướng
        dot_prod = u1 * v1 + u2 * v2
        norm_AB_sq = u1**2 + u2**2
        norm_AC_sq = v1**2 + v2**2
    
        len_AB_latex = latex(sqrt(norm_AB_sq))
        len_AC_latex = latex(sqrt(norm_AC_sq))
        cos_val = Rational(dot_prod, 1) / (sqrt(norm_AB_sq) * sqrt(norm_AC_sq))
        cos_latex = latex(sp.simplify(cos_val))
    
        # Tính góc BAC ra độ và phút (làm tròn đến phút)
        angle_rad = math.acos(float(cos_val))
        angle_deg_float = math.degrees(angle_rad)
        total_minutes_dec = Decimal(str(angle_deg_float * 60)).quantize(Decimal('1'), rounding=ROUND_HALF_UP)
        total_minutes = int(total_minutes_dec)
        deg_val = total_minutes // 60
        min_val = total_minutes % 60
    
        if min_val == 0:
            goc_kq_str = "%d^\\circ" % deg_val
        else:
            goc_kq_str = "%d^\\circ %02d'" % (deg_val, min_val)
    
        # Tính góc phương vị của AB và AC để vẽ cung góc tại trạm bơm A chính xác theo vị trí random
        ang_AB = math.degrees(math.atan2(u2, u1))
        ang_AC = math.degrees(math.atan2(v2, v1))
    
        # Định dạng số nguyên dương/âm trong phép trừ tọa độ
        def fmt_sub(val):
            return "(%d)" % val if val < 0 else "%d" % val
    
        # Tạo các cụm cỏ và hoa dại trang trí trên sân vườn, tự động tránh đè lên máy bơm, bồn hoa, cổng và nhãn
        avoid_zones = [
            (Ax - 0.42, Ay + 0.15, 0.95, 0.72),   # Thân máy bơm A
            (Ax + 0.95, Ay - 0.35, 1.25, 0.48),   # Nhãn Trạm bơm A
            (Bx, By, 0.95, 0.55),                 # Bồn hoa B
            (Bx, By + 0.55, 1.15, 0.45),          # Nhãn Bồn hoa B
            (Cx, Cy, 0.95, 0.55),                 # Bồn hoa C
            (Cx, Cy + 0.55, 1.15, 0.45),          # Nhãn Bồn hoa C
            (Mx + 0.55, 0.35, 0.95, 0.55),        # Cổng M
            (Mx + 0.58, 0.90, 1.00, 0.45),        # Nhãn Cổng M
        ]
    
        def is_clear(px, py):
            for zx, zy, rx, ry in avoid_zones:
                if abs(px - zx) < rx and abs(py - zy) < ry:
                    return False
            return True
    
        tuft_candidates = [
            (0.6, 5.8), (1.9, 5.4), (0.6, 4.5), (1.7, 4.1), (0.8, 3.4),
            (5.5, 5.8), (7.6, 5.8), (8.6, 5.5), (6.6, 5.0), (5.0, 4.5),
            (2.8, 3.3), (5.8, 4.1), (8.5, 3.1), (6.5, 2.6), (3.8, 2.2),
            (6.4, 1.8), (4.8, 1.2), (8.5, 1.5), (0.8, 0.6), (2.2, 0.4),
            (5.2, 0.4), (8.5, 0.5)
        ]
        grass_lines = []
        for gx0, gy0 in tuft_candidates:
            gx = gx0 + random.uniform(-0.15, 0.15)
            gy = gy0 + random.uniform(-0.12, 0.12)
            if 0.3 <= gx <= 8.9 and 0.25 <= gy <= 6.1 and is_clear(gx, gy):
                grass_lines.append(
                    "\\draw[green!48!black, line width=0.65pt] (%.2f,%.2f) -- ++(-0.12,0.15) "
                    "(%.2f,%.2f) -- ++(-0.04,0.20) (%.2f,%.2f) -- ++(0.05,0.19) (%.2f,%.2f) -- ++(0.13,0.13);"
                    % (gx, gy, gx, gy, gx, gy, gx, gy)
                )
        for gx in [0.45, 2.25, 4.55, 6.85, 8.65]:
            grass_lines.append(
                "\\draw[green!48!black, line width=0.65pt] (%.2f,-1.18) -- ++(-0.10,0.13) "
                "(%.2f,-1.18) -- ++(-0.03,0.17) (%.2f,-1.18) -- ++(0.04,0.16) (%.2f,-1.18) -- ++(0.11,0.12);"
                % (gx, gx, gx, gx)
            )
        grass_tikz = "\n".join(grass_lines)
    
        daisy_candidates = [
            (1.3, 4.9), (8.3, 3.8), (7.6, 2.3), (3.9, 0.65), (8.8, 0.75)
        ]
        daisy_lines = []
        for dx0, dy0 in daisy_candidates:
            dx = dx0 + random.uniform(-0.15, 0.15)
            dy = dy0 + random.uniform(-0.12, 0.12)
            if 0.4 <= dx <= 8.9 and 0.35 <= dy <= 5.9 and is_clear(dx, dy):
                daisy_lines.append(
                    "\\begin{scope}[shift={(%.2f,%.2f)}]\n"
                    "  \\fill[green!55!black] (-0.11,-0.02) ellipse (0.09 and 0.035) (0.11,-0.02) ellipse (0.09 and 0.035);\n"
                    "  \\foreach \\ang in {0,72,144,216,288}{\\fill[white] ($(0,0.05)+(\\ang:0.06)$) circle (0.038);}\n"
                    "  \\fill[yellow!90!orange] (0,0.05) circle (0.04);\n"
                    "\\end{scope}"
                    % (dx, dy)
                )
        daisy_tikz = "\n".join(daisy_lines)
    
        # Xây dựng hình vẽ TikZ mô phỏng khu vườn theo hình mẫu với vị trí máy bơm và các đối tượng được random
        hinh_ve_template = r"""\begin{center} \scalebox{0.6}{
    \begin{tikzpicture}[scale=0.88, font=\footnotesize\sffamily, line join=round, line cap=round, >=stealth]
    \begin{scope}
    \clip[rounded corners=6pt] (-1.65,-1.25) rectangle (10.25,7.35);
    \shade[top color=cyan!18!white, bottom color=cyan!6!white] (-1.65,6.45) rectangle (10.25,7.35);
    \shade[top color=lime!75!green!92, bottom color=green!60!lime!88] (-1.65,-1.25) rectangle (10.25,6.55);
    \fill[orange!18!brown!30] (-0.82,-0.92) rectangle (0.0,6.58);
    \fill[orange!18!brown!30] (-0.82,-0.92) rectangle (9.45,0.0);
    \draw[brown!40!orange!55, line width=0.6pt] (-0.82,6.58) -- (-0.82,-0.92) -- (9.45,-0.92);
    \shade[top color=lime!65!green!85, bottom color=lime!50!green!95] (0.0,0.0) rectangle (9.35,6.50);
    \filldraw[fill=brown!65!orange!80, draw=brown!55!black, line width=0.5pt] (0.05,6.58) rectangle (9.05,6.68);
    \filldraw[fill=brown!65!orange!80, draw=brown!55!black, line width=0.5pt] (0.05,6.84) rectangle (9.05,6.94);
    \foreach \px in {0.20,0.62,1.04,1.46,1.88,2.30,2.72,3.14,3.56,3.98,4.40,4.82,5.24,5.66,6.08,6.50,6.92,7.34,7.76,8.18,8.60}{
      \filldraw[left color=orange!45!brown!75, right color=brown!80!black!65, draw=brown!50!black, line width=0.5pt, rounded corners=2pt] (\px,6.44) rectangle (\px+0.26,7.06);
      \fill[brown!40!black] (\px+0.13,6.63) circle (0.6pt) (\px+0.13,6.89) circle (0.6pt);
    }
    \foreach \fx in {-1.22, 9.65}{
      \filldraw[fill=brown!70!orange!75, draw=brown!50!black, line width=0.5pt] (\fx-0.08,0.25) rectangle (\fx+0.08,5.85);
      \foreach \fy in {0.45,1.05,1.65,2.25,2.85,3.45,4.05,4.65,5.25,5.80}{
        \filldraw[fill=orange!50!brown!80, draw=brown!50!black, line width=0.5pt, rounded corners=1.5pt] (\fx-0.13,\fy-0.12) rectangle (\fx+0.13,\fy+0.12);
        \fill[yellow!35!brown!55] (\fx-0.08,\fy-0.04) rectangle (\fx+0.08,\fy+0.06);
      }
    }
    \foreach \tx in {-1.12, 9.58}{
      \fill[green!35!black, opacity=0.3] (\tx,5.85) ellipse (0.55 and 0.16);
      \filldraw[fill=brown!75!black, draw=brown!40!black, line width=0.6pt] (\tx-0.12,5.85) -- (\tx-0.09,6.45) -- (\tx+0.09,6.45) -- (\tx+0.12,5.85) -- cycle;
      \fill[green!45!black] (\tx,6.62) circle (0.62) (\tx-0.42,6.48) circle (0.38) (\tx+0.42,6.48) circle (0.38) (\tx,7.02) circle (0.44);
      \fill[green!65!black!85] (\tx,6.68) circle (0.55) (\tx-0.38,6.56) circle (0.34) (\tx+0.38,6.56) circle (0.34) (\tx,7.06) circle (0.38);
      \fill[lime!70!green!90] (\tx-0.12,6.88) circle (0.30) (\tx+0.18,6.85) circle (0.26) (\tx,7.14) circle (0.24);
    }
    \foreach \bx in {-1.20, 9.65}{
      \fill[green!42!black] (\bx,-0.65) circle (0.52) (\bx-0.30,-0.95) circle (0.36) (\bx+0.32,-0.92) circle (0.38) (\bx,0.18) circle (0.38) (\bx-0.25,0.02) circle (0.28) (\bx+0.25,0.05) circle (0.26);
      \fill[green!65!black!85] (\bx,-0.60) circle (0.44) (\bx-0.24,-0.88) circle (0.30) (\bx+0.26,-0.86) circle (0.32) (\bx,0.22) circle (0.32) (\bx-0.18,0.08) circle (0.22);
      \fill[lime!70!green!85] (\bx-0.08,-0.45) circle (0.22) (\bx+0.14,-0.65) circle (0.20) (\bx-0.04,0.30) circle (0.18);
    }
    %(grass_tikz)s
    %(daisy_tikz)s
    \draw[->, line width=1.6pt, black] (-0.48,0) -- (9.15,0);
    \draw[->, line width=1.6pt, black] (0,-0.48) -- (0,7.08);
    \node[below left, font=\normalsize\bfseries] at (-0.04,-0.02) {$O$};
    \node[below, font=\normalsize\bfseries] at (8.95,-0.12) {$x$};
    \node[right, font=\normalsize\bfseries] at (0.12,6.92) {$y$};
    \node[fill=yellow!8!white, draw=brown!65!black, line width=0.8pt, rounded corners=6pt, inner xsep=10pt, inner ysep=3.5pt] at (4.45,-0.52) {\textbf{Hàng rào phía Nam (trục $Ox$)}};
    \coordinate (O) at (0,0);
    \coordinate (A) at (%(Ax).2f,%(Ay).2f);
    \coordinate (B) at (%(Bx).2f,%(By).2f);
    \coordinate (C) at (%(Cx).2f,%(Cy).2f);
    \coordinate (M) at (%(Mx).2f,0);
    \coordinate (H) at ($(A)!(C)!(B)$);
    \foreach \bed in {B,C}{
      \begin{scope}[shift={(\bed)}]
        \fill[green!35!black, opacity=0.35] (0,-0.16) ellipse (0.68 and 0.25);
        \filldraw[left color=brown!75!black, right color=brown!55!orange!85, draw=brown!40!black, line width=0.6pt] (-0.62,0) arc (180:360:0.62 and 0.24) -- (0.62,-0.16) arc (360:180:0.62 and 0.24) -- cycle;
        \filldraw[fill=brown!65!orange!80, draw=brown!40!black, line width=0.6pt] (0,0) ellipse (0.62 and 0.24);
        \fill[brown!38!black] (0,0) ellipse (0.52 and 0.18);
        \foreach \fx/\fy/\fr in {-0.38/0.02/0.14,-0.22/0.12/0.15,0.0/0.15/0.15,0.24/0.12/0.15,0.38/0.02/0.14,-0.28/-0.08/0.13,0.0/-0.10/0.14,0.28/-0.08/0.13}{
          \fill[green!62!black] (\fx,\fy) circle (\fr);
          \fill[lime!65!green] (\fx,\fy+0.03) circle (0.09);
        }
        \foreach \fx/\fy/\fc in {-0.38/0.06/pink!85!red,-0.20/0.17/orange!80!yellow,0.04/0.20/pink!80!magenta,0.26/0.15/white,0.40/0.04/yellow!85!orange,-0.24/-0.06/white,0.02/-0.08/pink!85!red,0.26/-0.06/orange!85!red}{
          \fill[\fc] (\fx,\fy) circle (0.075);
          \fill[yellow!95!orange] (\fx,\fy) circle (0.032);
        }
      \end{scope}
    }
    \begin{scope}[shift={(A)}]
      \filldraw[fill=cyan!25!blue!65, draw=blue!35!black, line width=0.7pt, rounded corners=1pt] (-0.82,-0.16) rectangle (-0.12,-0.08);
      \filldraw[top color=cyan!35!blue!55, bottom color=blue!40!cyan!75, draw=blue!35!black, line width=0.7pt, rounded corners=2pt] (-0.78,-0.08) rectangle (-0.30,0.32);
      \foreach \vy in {0.01,0.10,0.19}{
        \fill[white] (-0.72,\vy) rectangle (-0.36,\vy+0.045);
      }
      \filldraw[fill=cyan!25!white, draw=blue!35!black, line width=0.7pt, rounded corners=1pt] (-0.30,-0.08) rectangle (-0.15,0.22);
      \draw[blue!35!black, line width=1.4pt] (-0.22,0.22) -- (-0.22,0.54);
      \filldraw[fill=cyan!65!blue!70, draw=blue!35!black, line width=0.6pt] (-0.22,0.52) -- (-0.01,0.52) -- (-0.01,0.39) -- (-0.22,0.39) -- cycle;
    \end{scope}
    \begin{scope}[shift={(M)}]
      \filldraw[fill=brown!70!orange!80, draw=brown!45!black, line width=0.5pt] (0.14,0.14) rectangle (1.02,0.22);
      \filldraw[fill=brown!70!orange!80, draw=brown!45!black, line width=0.5pt] (0.14,0.36) rectangle (1.02,0.44);
      \foreach \gx/\gh in {0.16/0.48, 0.34/0.56, 0.52/0.60, 0.70/0.56, 0.88/0.48}{
        \filldraw[left color=orange!45!brown!80, right color=brown!80!black!65, draw=brown!45!black, line width=0.5pt, rounded corners=1.5pt] (\gx,0.02) rectangle (\gx+0.13,\gh);
      }
    \end{scope}
    \fill[green!50!black, opacity=0.18] (A) -- ($(A)+(%(ang_AB).2f:0.75cm)$) arc (%(ang_AB).2f:%(ang_AC).2f:0.75cm) -- cycle;
    \draw[line width=1.1pt, black] ($(A)+(%(ang_AB).2f:0.75cm)$) arc (%(ang_AB).2f:%(ang_AC).2f:0.75cm);
    \draw[line width=1.4pt, black] (B) -- (A) -- (C);
    \draw[line width=1.4pt, dashed, black] (C) -- (M);
    \draw[line width=1.1pt, black] ($(H)!0.28cm!(A)$) -- ($(H)!0.28cm!(A)+(H)!0.28cm!(M)-(H)$) -- ($(H)!0.28cm!(M)$);
    \fill[black] (A) circle (2.6pt) (B) circle (2.6pt) (C) circle (2.6pt);
    \filldraw[fill=white, draw=black, line width=1.4pt] (M) circle (2.8pt);
    \node[anchor=north west, fill=white, draw=green!45!black, line width=0.7pt, rounded corners=4pt, inner xsep=5pt, inner ysep=2.5pt] at ($(A)+(0.02,-0.14)$) {\textbf{Trạm bơm $%(ptA)s$}};
    \node[fill=white, draw=green!45!black, line width=0.7pt, rounded corners=4pt, inner xsep=5pt, inner ysep=2.5pt] at ($(B)+(0,0.52)$) {\textbf{Bồn hoa $%(ptB)s$}};
    \node[fill=white, draw=green!45!black, line width=0.7pt, rounded corners=4pt, inner xsep=5pt, inner ysep=2.5pt] at ($(C)+(0,0.52)$) {\textbf{Bồn hoa $%(ptC)s$}};
    \node[fill=white, draw=green!45!black, line width=0.7pt, rounded corners=4pt, inner xsep=5pt, inner ysep=2.5pt] at ($(M)+(0.58,0.88)$) {\textbf{Cổng $%(ptM)s$}};
    \end{scope}
    \end{tikzpicture} }
    \end{center}
    """
    
        hinh_ve = hinh_ve_template % {
            'grass_tikz': grass_tikz,
            'daisy_tikz': daisy_tikz,
            'Ax': Ax, 'Ay': Ay,
            'Bx': Bx, 'By': By,
            'Cx': Cx, 'Cy': Cy,
            'Mx': Mx,
            'ang_AB': ang_AB,
            'ang_AC': ang_AC,
            'ptA': ptA, 'ptB': ptB, 'ptC': ptC, 'ptM': ptM,
        }
    
        # Nội dung câu hỏi
        noidungcauhoi = (
            '''Một kiến trúc sư vẽ sơ đồ một khu vườn lên mặt phẳng tọa độ $Oxy$ (đơn vị trên mỗi trục là mét), trong đó hàng rào phía Nam của khu vườn nằm dọc theo trục $Ox$. Trong vườn, người ta bố trí một trạm bơm nước tại điểm $%s(%d; %d)$ và hai bồn hoa lớn tại các vị trí $%s(%d; %d)$ và $%s(%d; %d)$.%s
    a) Tại trạm bơm $%s$, người ta lắp một vòi phun nước tự động có góc quay cố định. Để vòi phun có thể tưới phủ được cả hai bồn hoa $%s$ và $%s$, góc quay tối thiểu của vòi phun (tức là góc $\\widehat{%s%s%s}$) phải bằng bao nhiêu độ? (Làm tròn kết quả đến phút).\\\\
    b) Chủ vườn muốn mở một chiếc cổng $%s$ nằm trên hàng rào phía Nam (trục $Ox$) và xây một lối đi thẳng từ bồn hoa $%s$ ra cổng $%s$ sao cho lối đi $%s%s$ vuông góc với lối đi nối từ trạm bơm $%s$ đến bồn hoa $%s$. Hãy xác định tọa độ vị trí đặt cổng $%s$ trên bản vẽ.'''
            % (
                ptA, xA, yA, ptB, xB, yB, ptC, xC, yC,
                hinh_ve,
                ptA, ptB, ptC, ptB, ptA, ptC,
                ptM, ptC, ptM, ptC, ptM, ptA, ptB, ptM,
                
            )
        )
    
        # Nội dung lời giải
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
    \\item Ta có tọa độ hai vectơ chỉ hướng từ trạm bơm $%s$ đến hai bồn hoa $%s$ và $%s$ là:\\\\
    $\\overrightarrow{%s%s} = (%d - %s; %d - %s) = (%d; %d)$ và $\\overrightarrow{%s%s} = (%d - %s; %d - %s) = (%d; %d)$.\\\\
    Tính tích vô hướng và độ dài của hai vectơ: \\\\
    $\\overrightarrow{%s%s} \\cdot \\overrightarrow{%s%s} = %d \\cdot %d + %d \\cdot %d = %d + %d = %d$. \\\\
    $\\left|\\overrightarrow{%s%s}\\right| = \\sqrt{%d^2 + %d^2} = \\sqrt{%d} = %s$; $\\left|\\overrightarrow{%s%s}\\right| = \\sqrt{%d^2 + %d^2} = \\sqrt{%d} = %s$. \\\\
    Áp dụng công thức tính góc giữa hai vectơ: \\\\
    $\\cos \\widehat{%s%s%s} = \\cos\\left(\\overrightarrow{%s%s}, \\overrightarrow{%s%s}\\right) = \\dfrac{\\overrightarrow{%s%s} \\cdot \\overrightarrow{%s%s}}{\\left|\\overrightarrow{%s%s}\\right| \\cdot \\left|\\overrightarrow{%s%s}\\right|} = \\dfrac{%d}{%s \\cdot %s} = %s$.\\\\
    Suy ra: $\\widehat{%s%s%s} \\approx %s$. Vậy góc quay tối thiểu của vòi phun là $%s$. 
    \\item Vì cổng $%s$ nằm trên trục $Ox$ nên tọa độ của $%s$ có dạng $%s(x; 0)$. Khi đó:\\\\
    $\\overrightarrow{%s%s} = (x - %s; 0 - %s) = (x - %s; %d)$.\\\\
    Để lối đi $%s%s$ vuông góc với lối đi $%s%s$ thì $\\overrightarrow{%s%s} \\cdot \\overrightarrow{%s%s} = 0$, tức là:\\\\
    $%d(x - %s) + %d \\cdot (%d) = 0 \\Leftrightarrow %dx - %d - %d = 0 \\Leftrightarrow %dx = %d \\Leftrightarrow x = %d$.\\\\
    Vậy trên bản vẽ, kiến trúc sư cần đặt cổng $%s$ tại vị trí có tọa độ $%s(%d; 0)$ (cách gốc tọa độ $O$ một khoảng $%d$ m dọc theo hàng rào phía Nam).
    \\end{enumEX}'''
            % (
                ptA, ptB, ptC,
                ptA, ptB, xB, fmt_sub(xA), yB, fmt_sub(yA), u1, u2,
                ptA, ptC, xC, fmt_sub(xA), yC, fmt_sub(yA), v1, v2,
                ptA, ptB, ptA, ptC, u1, v1, u2, v2, u1 * v1, u2 * v2, dot_prod,
                ptA, ptB, u1, u2, norm_AB_sq, len_AB_latex,
                ptA, ptC, v1, v2, norm_AC_sq, len_AC_latex,
                ptB, ptA, ptC, ptA, ptB, ptA, ptC, ptA, ptB, ptA, ptC, ptA, ptB, ptA, ptC,
                dot_prod, len_AB_latex, len_AC_latex, cos_latex,
                ptB, ptA, ptC, goc_kq_str, goc_kq_str,
                ptM, ptM, ptM,
                ptC, ptM, fmt_sub(xC), fmt_sub(yC), fmt_sub(xC), -yC,
                ptC, ptM, ptA, ptB, ptC, ptM, ptA, ptB,
                u1, fmt_sub(xC), u2, -yC, u1, u1 * xC, u2 * yC, u1, u1 * xC + u2 * yC, xM,
                ptM, ptM, xM, xM
            )
        )
    
    # Xuất câu hỏi với đáp án và lời giải đã được xáo trộn
    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' + str(noidungcauhoi) + '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n')
    return content

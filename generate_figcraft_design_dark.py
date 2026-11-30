#!/usr/bin/env python3
"""
Generate Concept 2: Dark AMOLED & Cyber-Security Edition for HadirUMuslim in FigCraft Desktop.
Highlighting Cryptographic Proof, Dynamic QR Tokens, and Append-Only Hash Chain Integrity.
"""

import os
import sys
from figcraft_mcp.client import FigCraftLive

def create_dark_ui():
    fc = FigCraftLive(step_delay=0.01)
    print("Connected to FigCraft Engine. Initializing Dark AMOLED Concept...")

    SW, SH = 390, 844
    GAP = 60

    screens_config = [
        {"name": "Dark 1 - Login & Auth", "x": 0, "y": 0},
        {"name": "Dark 2 - Beranda Mahasiswa & Scan", "x": (SW + GAP) * 1, "y": 0},
        {"name": "Dark 3 - Proof Code & Sanggahan", "x": (SW + GAP) * 2, "y": 0},
        {"name": "Dark 4 - Dosen Dynamic QR Token", "x": (SW + GAP) * 3, "y": 0},
        {"name": "Dark 5 - Audit SHA-256 & Rekap", "x": (SW + GAP) * 4, "y": 0},
    ]

    screen_ids = []

    for sc in screens_config:
        sf = fc.tool("create_node", {
            "type": "frame",
            "name": sc["name"],
            "width": SW,
            "height": SH,
            "x": sc["x"],
            "y": sc["y"],
            "props": {"fills": ["#09090B"]}
        })
        screen_ids.append(sf["id"])
        fc.register_frame_origin(sf["id"], sc["x"], sc["y"])

    # -------------------------------------------------------------
    # SCREEN 1: DARK LOGIN & AUTH
    # -------------------------------------------------------------
    s1 = screen_ids[0]
    print("Building Dark Screen 1...")

    # Top Glowing Accent
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Top Glow Bar",
        "x": 0, "y": 0, "width": SW, "height": 6, "props": {"fills": ["#10B981"]}
    })

    # Univ Tag
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Univ Tag",
        "text": "UNIVERSITAS ALMUSLIM BIREUEN", "x": 24, "y": 48,
        "props": {"fontSize": 11, "fills": ["#10B981"], "fontStyle": "Bold", "letterSpacing": "2%"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "App Title",
        "text": "HadirUMuslim", "x": 24, "y": 68,
        "props": {"fontSize": 28, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Subtitle",
        "text": "Sistem Presensi Mahasiswa Berbasis QR Dinamis", "x": 24, "y": 104,
        "props": {"fontSize": 13, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })

    # Dark Segmented Role Switcher
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Role Track",
        "x": 24, "y": 140, "width": 342, "height": 44,
        "props": {"fills": ["#18181B"], "cornerRadius": 12, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    # Active Mahasiswa Pill
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Active Role Pill",
        "x": 28, "y": 144, "width": 110, "height": 36,
        "props": {"fills": ["#27272A"], "cornerRadius": 10}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Role Mahasiswa",
        "text": "Mahasiswa", "x": 48, "y": 154,
        "props": {"fontSize": 13, "fills": ["#10B981"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Role Dosen",
        "text": "Dosen", "x": 175, "y": 154,
        "props": {"fontSize": 13, "fills": ["#64748B"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Role Admin",
        "text": "Admin", "x": 285, "y": 154,
        "props": {"fontSize": 13, "fills": ["#64748B"], "fontStyle": "Medium"}
    })

    # Dark Card Container
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Login Card",
        "x": 24, "y": 204, "width": 342, "height": 390,
        "props": {"fills": ["#121215"], "cornerRadius": 16, "strokes": ["#27272A"], "strokeWeight": 1}
    })

    # NPM Input
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Label NPM",
        "text": "NPM / Nomor Induk Mahasiswa", "x": 44, "y": 226,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Input NPM Box",
        "x": 44, "y": 246, "width": 302, "height": 48,
        "props": {"fills": ["#18181B"], "cornerRadius": 12, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "NPM Value",
        "text": "2108107010042", "x": 58, "y": 261,
        "props": {"fontSize": 14, "fills": ["#F8FAFC"], "fontStyle": "Medium"}
    })

    # Sandi Input
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Label Sandi",
        "text": "Kata Sandi Akun", "x": 44, "y": 308,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Input Sandi Box",
        "x": 44, "y": 328, "width": 302, "height": 48,
        "props": {"fills": ["#18181B"], "cornerRadius": 12, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sandi Value",
        "text": "••••••••••••", "x": 58, "y": 343,
        "props": {"fontSize": 16, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })

    # Device binding check
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Checkbox Box",
        "x": 44, "y": 390, "width": 18, "height": 18,
        "props": {"fills": ["#10B981"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Remember Label",
        "text": "Kunci Perangkat (Single Binding)", "x": 70, "y": 392,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Forgot Password",
        "text": "Bantuan Sandi", "x": 262, "y": 392,
        "props": {"fontSize": 12, "fills": ["#10B981"], "fontStyle": "SemiBold"}
    })

    # Emerald CTA Button
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Btn Login",
        "x": 44, "y": 432, "width": 302, "height": 50,
        "props": {"fills": ["#10B981"], "cornerRadius": 12}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Btn Login Text",
        "text": "Masuk ke Sistem Presensi", "x": 108, "y": 448,
        "props": {"fontSize": 15, "fills": ["#09090B"], "fontStyle": "Bold"}
    })

    # Footnote
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Security Footnote",
        "text": "Validasi Geofencing 15m • Anti Fake GPS • SHA-256 Verified", "x": 50, "y": 500,
        "props": {"fontSize": 10, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Dark Security Badge Box
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Sec Box",
        "x": 24, "y": 620, "width": 342, "height": 72,
        "props": {"fills": ["#064E3B"], "cornerRadius": 12, "strokes": ["#047857"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sec Title",
        "text": "🛡️ Perlindungan Dua Arah & Audit Kriptografis", "x": 40, "y": 634,
        "props": {"fontSize": 12, "fills": ["#34D399"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sec Desc",
        "text": "Setiap presensi menghasilkan Kode Bukti & Rantai Hash SHA-256 yang tidak dapat dimanipulasi diam-diam.", "x": 40, "y": 652,
        "props": {"fontSize": 11, "fills": ["#A7F3D0"], "fontStyle": "Regular"}
    })


    # -------------------------------------------------------------
    # SCREEN 2: DARK BERANDA MAHASISWA & SCAN QR
    # -------------------------------------------------------------
    s2 = screen_ids[1]
    print("Building Dark Screen 2...")

    # Header Top Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Top Header",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#121215"], "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Greeting",
        "text": "Presensi Mahasiswa", "x": 24, "y": 36,
        "props": {"fontSize": 11, "fills": ["#10B981"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "User Name",
        "text": "Muhammad Hafizh (2108107010042)", "x": 24, "y": 52,
        "props": {"fontSize": 15, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })

    # Bento Module 1: Sesi Perkuliahan Berlangsung
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Bento Class Card",
        "x": 24, "y": 104, "width": 342, "height": 114,
        "props": {"fills": ["#141417"], "cornerRadius": 16, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Active Sesi Pill",
        "x": 40, "y": 118, "width": 88, "height": 22,
        "props": {"fills": ["#064E3B"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Active Sesi Text",
        "text": "• SESI BUKA", "x": 50, "y": 123,
        "props": {"fontSize": 10, "fills": ["#34D399"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Class Name",
        "text": "Pemrograman Mobile (Kelas A)", "x": 40, "y": 148,
        "props": {"fontSize": 16, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Class Info",
        "text": "Lab Komputer 2 • 08:00 - 10:00 WIB • Taufiq, M.Cs.", "x": 40, "y": 172,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })

    # Bento Module 2: Glowing Hero QR Scanner
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Hero Scan Box",
        "x": 24, "y": 234, "width": 342, "height": 230,
        "props": {"fills": ["#141417"], "cornerRadius": 20, "strokes": ["#10B981"], "strokeWeight": 1.5}
    })
    # Scanner viewfinder circle glow
    fc.tool("create_node", {
        "type": "ellipse", "parent": s2, "name": "Scanner Circle",
        "x": 158, "y": 256, "width": 74, "height": 74,
        "props": {"fills": ["#064E3B"], "strokes": ["#10B981"], "strokeWeight": 2}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Scanner Center Icon",
        "text": "[ ⛶ ]", "x": 178, "y": 282,
        "props": {"fontSize": 18, "fills": ["#34D399"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Scan Title",
        "text": "Pindai QR Presensi Dosen", "x": 98, "y": 344,
        "props": {"fontSize": 16, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Scan Sub",
        "text": "Geofence: Lab Komputer 2 (Radius 15m Aktif)", "x": 76, "y": 366,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })
    # Button Scan
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Btn Camera",
        "x": 44, "y": 396, "width": 302, "height": 48,
        "props": {"fills": ["#10B981"], "cornerRadius": 12}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Btn Camera Text",
        "text": "Buka Kamera Pemindai QR", "x": 105, "y": 411,
        "props": {"fontSize": 14, "fills": ["#09090B"], "fontStyle": "Bold"}
    })

    # Bento Module 3 & 4: Quick Metrics
    # Card Hadir
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Metric Hadir",
        "x": 24, "y": 480, "width": 164, "height": 92,
        "props": {"fills": ["#141417"], "cornerRadius": 14, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Hadir Title",
        "text": "Total Kehadiran", "x": 38, "y": 496,
        "props": {"fontSize": 11, "fills": ["#94A3B8"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Hadir Num",
        "text": "14 / 16", "x": 38, "y": 516,
        "props": {"fontSize": 20, "fills": ["#10B981"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Hadir Pct",
        "text": "88% • Memenuhi Syarat", "x": 38, "y": 542,
        "props": {"fontSize": 10, "fills": ["#34D399"], "fontStyle": "Regular"}
    })

    # Card Integritas
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Metric Integrity",
        "x": 202, "y": 480, "width": 164, "height": 92,
        "props": {"fills": ["#141417"], "cornerRadius": 14, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Integ Title",
        "text": "Integritas Data", "x": 216, "y": 496,
        "props": {"fontSize": 11, "fills": ["#94A3B8"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Integ Num",
        "text": "100%", "x": 216, "y": 516,
        "props": {"fontSize": 20, "fills": ["#3B82F6"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Integ Sub",
        "text": "SHA-256 Valid & Rantai Utuh", "x": 216, "y": 542,
        "props": {"fontSize": 10, "fills": ["#60A5FA"], "fontStyle": "Regular"}
    })

    # Bottom Nav Bar Dark
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Bottom Nav",
        "x": 0, "y": SH - 68, "width": SW, "height": 68,
        "props": {"fills": ["#121215"], "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Beranda",
        "text": "Beranda", "x": 30, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#10B981"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Jadwal",
        "text": "Jadwal", "x": 130, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Riwayat",
        "text": "Riwayat", "x": 226, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Profil",
        "text": "Profil", "x": 322, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Medium"}
    })


    # -------------------------------------------------------------
    # SCREEN 3: DARK BUKTI KRIPTOGRAFIS & SANGGAHAN
    # -------------------------------------------------------------
    s3 = screen_ids[2]
    print("Building Dark Screen 3...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#121215"], "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Proof Title",
        "text": "Bukti Presensi & Hak Sanggahan", "x": 24, "y": 44,
        "props": {"fontSize": 16, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })

    # High-Priority Digital Proof Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Proof Card Container",
        "x": 24, "y": 104, "width": 342, "height": 280,
        "props": {"fills": ["#141417"], "cornerRadius": 16, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Status Pill",
        "x": 40, "y": 120, "width": 140, "height": 24,
        "props": {"fills": ["#064E3B"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Status Terverifikasi",
        "text": "HADIR (TERVERIFIKASI)", "x": 48, "y": 126,
        "props": {"fontSize": 9, "fills": ["#34D399"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Course Title",
        "text": "Pemrograman Mobile • Sesi 12", "x": 40, "y": 154,
        "props": {"fontSize": 15, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Server Time",
        "text": "Waktu Scan Server: 26 Nov 2026, 08:14:22 WIB", "x": 40, "y": 176,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "GPS Info",
        "text": "Lokasi: Lab Komputer 2 (GPS Akurasi: 8 Meter - Valid)", "x": 40, "y": 196,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })

    # Proof Code Glowing Box
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Proof Code Box",
        "x": 40, "y": 226, "width": 310, "height": 52,
        "props": {"fills": ["#09090B"], "cornerRadius": 10, "strokes": ["#10B981"], "strokeWeight": 1.2}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Proof Code Label",
        "text": "KODE BUKTI DIGITAL RESMI:", "x": 52, "y": 234,
        "props": {"fontSize": 9, "fills": ["#94A3B8"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Proof Code Value",
        "text": "ALM-A82F-9C14-E7B2", "x": 52, "y": 250,
        "props": {"fontSize": 16, "fills": ["#10B981"], "fontStyle": "Bold"}
    })
    # Copy button
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Btn Salin Bukti",
        "x": 268, "y": 236, "width": 72, "height": 32,
        "props": {"fills": ["#10B981"], "cornerRadius": 8}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Btn Salin Text",
        "text": "Salin", "x": 290, "y": 245,
        "props": {"fontSize": 11, "fills": ["#09090B"], "fontStyle": "Bold"}
    })

    # Hash Receipt
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Receipt Hash",
        "text": "Receipt Hash: SHA-256 #7f83b1... (Rantai Audit Tak Terputus)", "x": 40, "y": 296,
        "props": {"fontSize": 10, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Dispute Banner
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Dispute Card",
        "x": 24, "y": 404, "width": 342, "height": 180,
        "props": {"fills": ["#271900"], "cornerRadius": 16, "strokes": ["#B45309"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Dispute Header",
        "text": "Hak Sanggahan Mahasiswa (Anti-Kecurangan)", "x": 40, "y": 420,
        "props": {"fontSize": 13, "fills": ["#FBBF24"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Dispute Desc",
        "text": "Dosen tidak diizinkan menghapus kehadiran Anda. Jika status diubah tanpa persetujuan, kode bukti di atas dapat diajukan ke Prodi untuk verifikasi otomatis.", "x": 40, "y": 444,
        "props": {"fontSize": 11, "fills": ["#FDE68A"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Btn Dispute",
        "x": 40, "y": 516, "width": 310, "height": 44,
        "props": {"fills": ["#F59E0B"], "cornerRadius": 10}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Btn Dispute Text",
        "text": "Ajukan Sanggahan Resmi ke Prodi", "x": 98, "y": 530,
        "props": {"fontSize": 13, "fills": ["#09090B"], "fontStyle": "Bold"}
    })

    # Bottom Nav
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Bottom Nav",
        "x": 0, "y": SH - 68, "width": SW, "height": 68,
        "props": {"fills": ["#121215"], "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Nav Riwayat Active",
        "text": "Riwayat", "x": 226, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#10B981"], "fontStyle": "Bold"}
    })


    # -------------------------------------------------------------
    # SCREEN 4: DARK PANEL DOSEN - QR DINAMIS (ANTI TITIP ABSEN)
    # -------------------------------------------------------------
    s4 = screen_ids[3]
    print("Building Dark Screen 4...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#121215"], "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Lecturer Title",
        "text": "Panel Dosen: Sesi Presensi Aktif", "x": 24, "y": 44,
        "props": {"fontSize": 16, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })

    # Class Info Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Class Card",
        "x": 24, "y": 100, "width": 342, "height": 72,
        "props": {"fills": ["#141417"], "cornerRadius": 14, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Info Class",
        "text": "Pemrograman Mobile (Kelas A)", "x": 40, "y": 116,
        "props": {"fontSize": 15, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Info Details",
        "text": "Pertemuan ke-12 • Lab Komputer 2 • Radius 15m Aktif", "x": 40, "y": 138,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })

    # Dark Glowing QR Container
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Card",
        "x": 24, "y": 188, "width": 342, "height": 330,
        "props": {"fills": ["#141417"], "cornerRadius": 18, "strokes": ["#10B981"], "strokeWeight": 1.5}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Box Inner",
        "x": 95, "y": 210, "width": 200, "height": 200,
        "props": {"fills": ["#09090B"], "cornerRadius": 12, "strokes": ["#27272A"], "strokeWeight": 2}
    })
    # Corner markers
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Corner 1",
        "x": 115, "y": 230, "width": 40, "height": 40,
        "props": {"fills": ["#10B981"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Corner 2",
        "x": 235, "y": 230, "width": 40, "height": 40,
        "props": {"fills": ["#10B981"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Corner 3",
        "x": 115, "y": 350, "width": 40, "height": 40,
        "props": {"fills": ["#10B981"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Center Logo",
        "x": 175, "y": 290, "width": 40, "height": 40,
        "props": {"fills": ["#10B981"], "cornerRadius": 8}
    })

    # Refresh Timer Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Timer Track",
        "x": 54, "y": 430, "width": 282, "height": 8,
        "props": {"fills": ["#27272A"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Timer Progress",
        "x": 54, "y": 430, "width": 200, "height": 8,
        "props": {"fills": ["#10B981"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Timer Label",
        "text": "Token QR Berubah Otomatis Dalam: 00:11 Detik", "x": 64, "y": 450,
        "props": {"fontSize": 12, "fills": ["#10B981"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Timer Sub",
        "text": "Foto QR kadaluarsa dalam 15s • Anti Titip Absen", "x": 80, "y": 472,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Real-Time Counter Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Counter Card",
        "x": 24, "y": 536, "width": 342, "height": 80,
        "props": {"fills": ["#141417"], "cornerRadius": 14, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Counter Title",
        "text": "Presensi Terkini Sesi 12:", "x": 40, "y": 552,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Counter Value",
        "text": "28 / 32 Mahasiswa Hadir (88%)", "x": 40, "y": 574,
        "props": {"fontSize": 16, "fills": ["#10B981"], "fontStyle": "Bold"}
    })

    # End session button
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Btn End Session",
        "x": 24, "y": 634, "width": 342, "height": 48,
        "props": {"fills": ["#DC2626"], "cornerRadius": 12}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Btn End Text",
        "text": "Tutup Sesi Presensi Perkuliahan", "x": 92, "y": 648,
        "props": {"fontSize": 14, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })


    # -------------------------------------------------------------
    # SCREEN 5: DARK REKAP & AUDIT LOG
    # -------------------------------------------------------------
    s5 = screen_ids[4]
    print("Building Dark Screen 5...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#121215"], "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Audit Title",
        "text": "Rekap Presensi & Log Audit SHA-256", "x": 24, "y": 44,
        "props": {"fontSize": 16, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })

    # Filter Tabs
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Filter Track",
        "x": 24, "y": 96, "width": 342, "height": 38,
        "props": {"fills": ["#18181B"], "cornerRadius": 10, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Tab All",
        "text": "Semua (32)", "x": 38, "y": 108,
        "props": {"fontSize": 12, "fills": ["#10B981"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Tab Hadir",
        "text": "Hadir (28)", "x": 124, "y": 108,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Tab Anomali",
        "text": "Verifikasi (1)", "x": 204, "y": 108,
        "props": {"fontSize": 12, "fills": ["#F59E0B"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Tab Sanggahan",
        "text": "Sanggahan (1)", "x": 290, "y": 108,
        "props": {"fontSize": 12, "fills": ["#94A3B8"], "fontStyle": "Medium"}
    })

    # Student Row 1
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Row 1 Box",
        "x": 24, "y": 146, "width": 342, "height": 72,
        "props": {"fills": ["#141417"], "cornerRadius": 12, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 1 Name",
        "text": "Muhammad Hafizh (2108107010042)", "x": 40, "y": 160,
        "props": {"fontSize": 13, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 1 Sub",
        "text": "Scan: 08:14 WIB • Bukti: ALM-A82F-9C14-E7B2", "x": 40, "y": 182,
        "props": {"fontSize": 11, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Row 1 Pill",
        "x": 294, "y": 164, "width": 56, "height": 22,
        "props": {"fills": ["#064E3B"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 1 Pill Text",
        "text": "HADIR", "x": 304, "y": 169,
        "props": {"fontSize": 9, "fills": ["#34D399"], "fontStyle": "Bold"}
    })

    # Student Row 2 (Anomaly)
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Row 2 Box",
        "x": 24, "y": 228, "width": 342, "height": 84,
        "props": {"fills": ["#271900"], "cornerRadius": 12, "strokes": ["#B45309"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 2 Name",
        "text": "Rahmat Hidayat (2108107010044)", "x": 40, "y": 242,
        "props": {"fontSize": 13, "fills": ["#FBBF24"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 2 Anomaly Info",
        "text": "Anomali: Koordinat identik dalam selang <5s", "x": 40, "y": 264,
        "props": {"fontSize": 11, "fills": ["#FDE68A"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 2 Note",
        "text": "Ditandai perlu verifikasi dosen/prodi (tidak langsung ditolak)", "x": 40, "y": 282,
        "props": {"fontSize": 10, "fills": ["#FBBF24"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Row 2 Pill",
        "x": 260, "y": 244, "width": 90, "height": 22,
        "props": {"fills": ["#78350F"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 2 Pill Text",
        "text": "VERIFIKASI", "x": 272, "y": 249,
        "props": {"fontSize": 9, "fills": ["#FDE68A"], "fontStyle": "Bold"}
    })

    # Dialog Edit Status (Dosen)
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Modal Sheet Container",
        "x": 24, "y": 328, "width": 342, "height": 330,
        "props": {"fills": ["#141417"], "cornerRadius": 16, "strokes": ["#10B981"], "strokeWeight": 1.5}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Sheet Title",
        "text": "Ubah Status Presensi (Transparan & Wajib Alasan)", "x": 40, "y": 348,
        "props": {"fontSize": 13, "fills": ["#F8FAFC"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Sheet Subtitle",
        "text": "Status awal QR tersimpan permanen. Mahasiswa akan menerima notifikasi bukti perubahan.", "x": 40, "y": 372,
        "props": {"fontSize": 11, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })

    # Status Selector Chips
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Status Chip Izin",
        "x": 40, "y": 412, "width": 80, "height": 32,
        "props": {"fills": ["#1E3A8A"], "cornerRadius": 8}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Chip Izin Text",
        "text": "Izin", "x": 68, "y": 420,
        "props": {"fontSize": 12, "fills": ["#93C5FD"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Status Chip Sakit",
        "x": 130, "y": 412, "width": 80, "height": 32,
        "props": {"fills": ["#78350F"], "cornerRadius": 8}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Chip Sakit Text",
        "text": "Sakit", "x": 156, "y": 420,
        "props": {"fontSize": 12, "fills": ["#FDE68A"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Status Chip Alpha",
        "x": 220, "y": 412, "width": 80, "height": 32,
        "props": {"fills": ["#7F1D1D"], "cornerRadius": 8}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Chip Alpha Text",
        "text": "Alpha", "x": 246, "y": 420,
        "props": {"fontSize": 12, "fills": ["#FCA5A5"], "fontStyle": "Bold"}
    })

    # Input Alasan
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Reason Label",
        "text": "Alasan Perubahan Status (Wajib Minimal 5 Karakter):", "x": 40, "y": 460,
        "props": {"fontSize": 11, "fills": ["#94A3B8"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Reason Input Box",
        "x": 40, "y": 480, "width": 310, "height": 48,
        "props": {"fills": ["#18181B"], "cornerRadius": 10, "strokes": ["#27272A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Reason Input Value",
        "text": "Surat dokter diserahkan via prodi jam 09.00", "x": 52, "y": 496,
        "props": {"fontSize": 12, "fills": ["#F8FAFC"], "fontStyle": "Medium"}
    })

    # Save button
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Btn Save Audit",
        "x": 40, "y": 546, "width": 310, "height": 46,
        "props": {"fills": ["#10B981"], "cornerRadius": 10}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Btn Save Audit Text",
        "text": "Simpan Perubahan & Catat Rantai SHA-256", "x": 62, "y": 560,
        "props": {"fontSize": 13, "fills": ["#09090B"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Audit Hash Footnote",
        "text": "Hash chaining append-only mendeteksi perubahan diam-diam", "x": 56, "y": 606,
        "props": {"fontSize": 10, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Save to file
    out_path = "d:/flutter/hadirumuslim/hadirumuslim_ui_dark.figcraft"
    print(f"Saving Dark AMOLED design file to: {out_path}...")
    fc.save(out_path)
    fc.close()
    print("Dark UI Design generation completed successfully!")

if __name__ == "__main__":
    create_dark_ui()


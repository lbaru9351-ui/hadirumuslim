#!/usr/bin/env python3
"""
Generate high-fidelity, Anti-Slop UI Design for HadirUMuslim in FigCraft Desktop.
Sistem Presensi Mahasiswa Berbasis QR Code - Universitas Almuslim (Skripsi M. Hafizh).
"""

import os
import sys
import json
from figcraft_mcp.client import FigCraftLive
from figcraft_mcp.icons import ICONS, ICON_BBOX

def create_ui():
    fc = FigCraftLive(step_delay=0.01)
    print("Connected to FigCraft Engine. Initializing design...")

    # Screen dimensions
    SW, SH = 390, 844
    GAP = 60

    screens_config = [
        {"name": "Screen 1 - Login & Auth", "x": 0, "y": 0},
        {"name": "Screen 2 - Beranda Mahasiswa & Scan QR", "x": (SW + GAP) * 1, "y": 0},
        {"name": "Screen 3 - Bukti Presensi & Sanggahan", "x": (SW + GAP) * 2, "y": 0},
        {"name": "Screen 4 - Dosen QR Dinamis", "x": (SW + GAP) * 3, "y": 0},
        {"name": "Screen 5 - Rekap & Audit Log Keamanan", "x": (SW + GAP) * 4, "y": 0},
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
            "props": {"fills": ["#F8F9FA"]}
        })
        screen_ids.append(sf["id"])
        fc.register_frame_origin(sf["id"], sc["x"], sc["y"])

    # -------------------------------------------------------------
    # SCREEN 1: LOGIN & AUTH SCREEN
    # -------------------------------------------------------------
    s1 = screen_ids[0]
    print("Building Screen 1 (Login & Auth)...")

    # Header decoration banner
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Top Accent Bar",
        "x": 0, "y": 0, "width": SW, "height": 8, "props": {"fills": ["#0F6B5C"]}
    })

    # Header Brand
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Univ Title",
        "text": "UNIVERSITAS ALMUSLIM", "x": 24, "y": 48,
        "props": {"fontSize": 12, "fills": ["#0F6B5C"], "fontStyle": "Bold", "letterSpacing": "1.5%"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "App Title",
        "text": "HadirUMuslim", "x": 24, "y": 68,
        "props": {"fontSize": 28, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Subtitle",
        "text": "Presensi Berbasis QR Dinamis & Integritas Kriptografis", "x": 24, "y": 104,
        "props": {"fontSize": 13, "fills": ["#475569"], "fontStyle": "Regular"}
    })

    # Segmented Role Tab Switcher (Anti-Slop: clean neutral track, white active pill)
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Role Track",
        "x": 24, "y": 140, "width": 342, "height": 44,
        "props": {"fills": ["#F1F2F6"], "cornerRadius": 12}
    })
    # Active Mahasiswa Pill
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Active Role Pill",
        "x": 28, "y": 144, "width": 110, "height": 36,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 10, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Role Mahasiswa",
        "text": "Mahasiswa", "x": 48, "y": 154,
        "props": {"fontSize": 13, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Role Dosen",
        "text": "Dosen", "x": 175, "y": 154,
        "props": {"fontSize": 13, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Role Admin",
        "text": "Admin / Prodi", "x": 265, "y": 154,
        "props": {"fontSize": 13, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })

    # Login Card Container
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Login Card",
        "x": 24, "y": 204, "width": 342, "height": 390,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 16, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })

    # Input NPM
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Label NPM",
        "text": "NPM Mahasiswa", "x": 44, "y": 226,
        "props": {"fontSize": 12, "fills": ["#475569"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Input NPM Box",
        "x": 44, "y": 246, "width": 302, "height": 48,
        "props": {"fills": ["#F8FAFC"], "cornerRadius": 12, "strokes": ["#CBD5E1"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "NPM Value",
        "text": "2108107010042", "x": 58, "y": 261,
        "props": {"fontSize": 14, "fills": ["#1E1E2D"], "fontStyle": "Medium"}
    })

    # Input Password
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Label Sandi",
        "text": "Kata Sandi", "x": 44, "y": 308,
        "props": {"fontSize": 12, "fills": ["#475569"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Input Sandi Box",
        "x": 44, "y": 328, "width": 302, "height": 48,
        "props": {"fills": ["#F8FAFC"], "cornerRadius": 12, "strokes": ["#CBD5E1"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sandi Value",
        "text": "••••••••••••", "x": 58, "y": 343,
        "props": {"fontSize": 16, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })

    # Checkbox Remember & Forgot password
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Checkbox Box",
        "x": 44, "y": 390, "width": 18, "height": 18,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Remember Label",
        "text": "Ingat Perangkat Ini", "x": 70, "y": 392,
        "props": {"fontSize": 12, "fills": ["#475569"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Forgot Password",
        "text": "Bantuan Login?", "x": 260, "y": 392,
        "props": {"fontSize": 12, "fills": ["#0F6B5C"], "fontStyle": "SemiBold"}
    })

    # CTA Button
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Btn Login",
        "x": 44, "y": 432, "width": 302, "height": 50,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 12}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Btn Login Text",
        "text": "Masuk ke Sistem", "x": 136, "y": 448,
        "props": {"fontSize": 15, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Device binding note
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Device Note",
        "text": "Perangkat terikat ke akun untuk mencegah titip absen", "x": 58, "y": 498,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Regular"}
    })

    # Security Card Footer
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Sec Box",
        "x": 24, "y": 620, "width": 342, "height": 72,
        "props": {"fills": ["#E6F4F1"], "cornerRadius": 12, "strokes": ["#B2DFDB"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sec Title",
        "text": "Perlindungan Dua Arah & Audit Kriptografis", "x": 44, "y": 634,
        "props": {"fontSize": 12, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sec Desc",
        "text": "Setiap presensi menghasilkan Kode Bukti & Rantai Hash SHA-256 yang tidak dapat dimanipulasi diam-diam.", "x": 44, "y": 652,
        "props": {"fontSize": 11, "fills": ["#004D40"], "fontStyle": "Regular"}
    })


    # -------------------------------------------------------------
    # SCREEN 2: BERANDA MAHASISWA & SCAN QR
    # -------------------------------------------------------------
    s2 = screen_ids[1]
    print("Building Screen 2 (Student Home & QR)...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 90,
        "props": {"fills": ["#0F6B5C"]}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Greeting",
        "text": "Assalamu'alaikum,", "x": 24, "y": 38,
        "props": {"fontSize": 12, "fills": ["#E6F4F1"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "User Name",
        "text": "Muhammad Hafizh", "x": 24, "y": 54,
        "props": {"fontSize": 18, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Student Badge Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Student Profile Card",
        "x": 24, "y": 106, "width": 342, "height": 68,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 14, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Prodi Label",
        "text": "Informatika • Semester 7", "x": 40, "y": 120,
        "props": {"fontSize": 13, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "NPM Subtitle",
        "text": "NPM: 2108107010042 • Universitas Almuslim", "x": 40, "y": 140,
        "props": {"fontSize": 12, "fills": ["#475569"], "fontStyle": "Regular"}
    })

    # Active Class Schedule Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Active Class Card",
        "x": 24, "y": 190, "width": 342, "height": 118,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 16, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    # Status Pill Sesi Aktif
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Pill Sesi Aktif",
        "x": 40, "y": 204, "width": 84, "height": 24,
        "props": {"fills": ["#DCFCE7"], "cornerRadius": 12}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Pill Sesi Text",
        "text": "SESI AKTIF", "x": 52, "y": 210,
        "props": {"fontSize": 10, "fills": ["#15803D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Class Name",
        "text": "Pemrograman Mobile (Kelas A)", "x": 40, "y": 236,
        "props": {"fontSize": 16, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Class Detail",
        "text": "Lab Komputer 2 • 08:00 - 10:00 WIB • Dosen: Taufiq, S.T., M.Cs.", "x": 40, "y": 260,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Hero QR Scanner Action Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Hero Scan Card",
        "x": 24, "y": 324, "width": 342, "height": 220,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 18, "strokes": ["#0F6B5C"], "strokeWeight": 1.5}
    })
    # Scanner icon container circle
    fc.tool("create_node", {
        "type": "ellipse", "parent": s2, "name": "Scan Icon BG",
        "x": 161, "y": 346, "width": 68, "height": 68,
        "props": {"fills": ["#E6F4F1"]}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Scan Hero Title",
        "text": "Pindai QR Presensi Sesi 12", "x": 92, "y": 426,
        "props": {"fontSize": 16, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Scan Hero Subtitle",
        "text": "Radius GPS valid: 15m dari Lab Komputer 2", "x": 78, "y": 448,
        "props": {"fontSize": 12, "fills": ["#64748B"], "fontStyle": "Regular"}
    })
    # Button Scan
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Btn Open Camera",
        "x": 44, "y": 476, "width": 302, "height": 48,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 12}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Btn Camera Text",
        "text": "Buka Kamera Pemindai QR", "x": 105, "y": 491,
        "props": {"fontSize": 14, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Statistics Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Stats Card",
        "x": 24, "y": 560, "width": 342, "height": 88,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 14, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Stats Title",
        "text": "Ringkasan Kehadiran Semester Ini", "x": 40, "y": 574,
        "props": {"fontSize": 12, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })
    # Stat columns: Hadir 14, Izin 1, Sakit 1, Persen 88%
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Col Hadir",
        "text": "14 Hadir", "x": 40, "y": 602,
        "props": {"fontSize": 13, "fills": ["#15803D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Col Izin",
        "text": "1 Izin", "x": 120, "y": 602,
        "props": {"fontSize": 13, "fills": ["#2563EB"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Col Sakit",
        "text": "1 Sakit", "x": 185, "y": 602,
        "props": {"fontSize": 13, "fills": ["#D97706"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Col Persen",
        "text": "88% (Aman)", "x": 270, "y": 602,
        "props": {"fontSize": 13, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })

    # Modern Flat Bottom Navigation Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Bottom Nav Bar",
        "x": 0, "y": SH - 68, "width": SW, "height": 68,
        "props": {"fills": ["#FFFFFF"], "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    # Tab 1: Beranda (Active)
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Beranda",
        "text": "Beranda", "x": 30, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    # Tab 2: Jadwal
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Jadwal",
        "text": "Jadwal", "x": 130, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })
    # Tab 3: Riwayat
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Riwayat",
        "text": "Riwayat", "x": 226, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })
    # Tab 4: Profil
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Profil",
        "text": "Profil", "x": 322, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })


    # -------------------------------------------------------------
    # SCREEN 3: RIWAYAT & BUKTI PRESENSI (DUAL PROTECTION)
    # -------------------------------------------------------------
    s3 = screen_ids[2]
    print("Building Screen 3 (Proof & Disputes)...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#0F6B5C"]}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Proof Title",
        "text": "Bukti Presensi & Hak Sanggahan", "x": 24, "y": 44,
        "props": {"fontSize": 17, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # High-Priority Digital Proof Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Digital Proof Card",
        "x": 24, "y": 104, "width": 342, "height": 280,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 16, "strokes": ["#CBD5E1"], "strokeWeight": 1}
    })
    # Header of proof
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Card Status Pill",
        "x": 40, "y": 120, "width": 140, "height": 24,
        "props": {"fills": ["#DCFCE7"], "cornerRadius": 12}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Status Terverifikasi",
        "text": "HADIR (TERVERIFIKASI)", "x": 48, "y": 126,
        "props": {"fontSize": 9, "fills": ["#15803D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Course Title",
        "text": "Pemrograman Mobile • Sesi 12", "x": 40, "y": 154,
        "props": {"fontSize": 15, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Timestamp",
        "text": "Waktu Scan Server: 26 Nov 2026, 08:14:22 WIB", "x": 40, "y": 176,
        "props": {"fontSize": 12, "fills": ["#475569"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Location GPS",
        "text": "Lokasi: Lab Komputer 2 (GPS Akurasi: 8 Meter - Valid)", "x": 40, "y": 196,
        "props": {"fontSize": 12, "fills": ["#475569"], "fontStyle": "Regular"}
    })

    # Proof Code Highlight Box
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Proof Code Box",
        "x": 40, "y": 226, "width": 310, "height": 52,
        "props": {"fills": ["#F8FAFC"], "cornerRadius": 10, "strokes": ["#0F6B5C"], "strokeWeight": 1.2}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Proof Code Label",
        "text": "KODE BUKTI PRESENSI DIGITAL:", "x": 52, "y": 234,
        "props": {"fontSize": 10, "fills": ["#64748B"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Proof Code Value",
        "text": "ALM-A82F-9C14-E7B2", "x": 52, "y": 250,
        "props": {"fontSize": 16, "fills": ["#0F6B5C"], "fontStyle": "Bold", "letterSpacing": "1%"}
    })
    # Copy button icon representation
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Btn Salin Bukti",
        "x": 268, "y": 236, "width": 72, "height": 32,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 8}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Btn Salin Text",
        "text": "Salin", "x": 290, "y": 245,
        "props": {"fontSize": 11, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Hash Chain Integrity Tag
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Hash Receipt",
        "text": "Receipt Hash: SHA-256 #7f83b1... (Rantai Audit Tak Terputus)", "x": 40, "y": 296,
        "props": {"fontSize": 10, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Dispute / Sanggahan Banner
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Dispute Card",
        "x": 24, "y": 404, "width": 342, "height": 180,
        "props": {"fills": ["#FFFBEB"], "cornerRadius": 16, "strokes": ["#FDE68A"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Dispute Header",
        "text": "Hak Sanggahan Mahasiswa (Anti-Kecurangan)", "x": 40, "y": 420,
        "props": {"fontSize": 13, "fills": ["#92400E"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Dispute Desc",
        "text": "Dosen tidak diizinkan menghapus kehadiran Anda. Jika status diubah tanpa persetujuan, kode bukti di atas dapat diajukan ke Prodi untuk verifikasi otomatis.", "x": 40, "y": 444,
        "props": {"fontSize": 11, "fills": ["#78350F"], "fontStyle": "Regular"}
    })
    # Button Ajukan Sanggahan
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Btn Dispute",
        "x": 40, "y": 516, "width": 310, "height": 44,
        "props": {"fills": ["#D97706"], "cornerRadius": 10}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Btn Dispute Text",
        "text": "Ajukan Sanggahan Resmi ke Prodi", "x": 98, "y": 530,
        "props": {"fontSize": 13, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # History list teaser
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Prev Session Card",
        "x": 24, "y": 604, "width": 342, "height": 72,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Prev Title",
        "text": "Pertemuan 11 - Arsitektur State Management", "x": 40, "y": 620,
        "props": {"fontSize": 13, "fills": ["#1E1E2D"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Prev Sub",
        "text": "19 Nov 2026 • Hadir • Bukti: ALM-C119-44F2-81AA", "x": 40, "y": 642,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Bottom Nav
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Bottom Nav Bar",
        "x": 0, "y": SH - 68, "width": SW, "height": 68,
        "props": {"fills": ["#FFFFFF"], "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Nav Riwayat Active",
        "text": "Riwayat", "x": 226, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })


    # -------------------------------------------------------------
    # SCREEN 4: PANEL DOSEN - QR DINAMIS (ANTI TITIP ABSEN)
    # -------------------------------------------------------------
    s4 = screen_ids[3]
    print("Building Screen 4 (Lecturer Dynamic QR)...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#0F6B5C"]}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Lecturer Title",
        "text": "Panel Dosen: Sesi Presensi Aktif", "x": 24, "y": 44,
        "props": {"fontSize": 17, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Class Info Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Class Info Card",
        "x": 24, "y": 100, "width": 342, "height": 72,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 14, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Info Class",
        "text": "Pemrograman Mobile (Kelas A)", "x": 40, "y": 116,
        "props": {"fontSize": 15, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Info Details",
        "text": "Pertemuan ke-12 • Lab Komputer 2 • Radius 15m Aktif", "x": 40, "y": 138,
        "props": {"fontSize": 12, "fills": ["#475569"], "fontStyle": "Regular"}
    })

    # Dynamic QR Box Frame
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Card",
        "x": 24, "y": 188, "width": 342, "height": 330,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 18, "strokes": ["#0F6B5C"], "strokeWeight": 1.5}
    })
    # Simulated QR Pattern Canvas
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Box Inner",
        "x": 95, "y": 210, "width": 200, "height": 200,
        "props": {"fills": ["#F8FAFC"], "cornerRadius": 12, "strokes": ["#1E1E2D"], "strokeWeight": 3}
    })
    # Corner markers
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Corner 1",
        "x": 115, "y": 230, "width": 40, "height": 40,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Corner 2",
        "x": 235, "y": 230, "width": 40, "height": 40,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Corner 3",
        "x": 115, "y": 350, "width": 40, "height": 40,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 4}
    })
    # Center payload icon
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "QR Center Logo",
        "x": 175, "y": 290, "width": 40, "height": 40,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 8}
    })

    # Refresh Timer Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Timer Track",
        "x": 54, "y": 430, "width": 282, "height": 8,
        "props": {"fills": ["#E2E8F0"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Timer Progress",
        "x": 54, "y": 430, "width": 200, "height": 8,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 4}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Timer Label",
        "text": "Token QR Berubah Otomatis Dalam: 00:11 Detik", "x": 64, "y": 450,
        "props": {"fontSize": 12, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Timer Sub",
        "text": "Foto QR kadaluarsa dalam 15s • Anti Titip Absen", "x": 80, "y": 472,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Regular"}
    })

    # Real-Time Counter Card
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Counter Card",
        "x": 24, "y": 536, "width": 342, "height": 80,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 14, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Counter Title",
        "text": "Presensi Terkini Sesi 12:", "x": 40, "y": 552,
        "props": {"fontSize": 12, "fills": ["#64748B"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Counter Value",
        "text": "28 / 32 Mahasiswa Hadir (88%)", "x": 40, "y": 574,
        "props": {"fontSize": 16, "fills": ["#15803D"], "fontStyle": "Bold"}
    })

    # Close Session CTA
    fc.tool("create_node", {
        "type": "rectangle", "parent": s4, "name": "Btn End Session",
        "x": 24, "y": 634, "width": 342, "height": 48,
        "props": {"fills": ["#EF4444"], "cornerRadius": 12}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s4, "name": "Btn End Text",
        "text": "Tutup Sesi Presensi Perkuliahan", "x": 92, "y": 648,
        "props": {"fontSize": 14, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })


    # -------------------------------------------------------------
    # SCREEN 5: REKAP PRESENSI, AUDIT LOG & SANGGAHAN
    # -------------------------------------------------------------
    s5 = screen_ids[4]
    print("Building Screen 5 (Audit Log & Disputes)...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#0F6B5C"]}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Audit Title",
        "text": "Rekap Presensi & Log Audit SHA-256", "x": 24, "y": 44,
        "props": {"fontSize": 16, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Filter Tabs
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Filter Track",
        "x": 24, "y": 96, "width": 342, "height": 38,
        "props": {"fills": ["#F1F2F6"], "cornerRadius": 10}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Tab All",
        "text": "Semua (32)", "x": 38, "y": 108,
        "props": {"fontSize": 12, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Tab Hadir",
        "text": "Hadir (28)", "x": 124, "y": 108,
        "props": {"fontSize": 12, "fills": ["#64748B"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Tab Anomali",
        "text": "Verifikasi (1)", "x": 204, "y": 108,
        "props": {"fontSize": 12, "fills": ["#D97706"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Tab Sanggahan",
        "text": "Sanggahan (1)", "x": 290, "y": 108,
        "props": {"fontSize": 12, "fills": ["#64748B"], "fontStyle": "Medium"}
    })

    # Student Row 1 (Normal Hadir)
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Row 1 Box",
        "x": 24, "y": 146, "width": 342, "height": 72,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 1 Name",
        "text": "Muhammad Hafizh (2108107010042)", "x": 40, "y": 160,
        "props": {"fontSize": 13, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 1 Sub",
        "text": "Scan: 08:14 WIB • Bukti: ALM-A82F-9C14-E7B2", "x": 40, "y": 182,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })
    # Status Pill
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Row 1 Pill",
        "x": 294, "y": 164, "width": 56, "height": 22,
        "props": {"fills": ["#DCFCE7"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 1 Pill Text",
        "text": "HADIR", "x": 304, "y": 169,
        "props": {"fontSize": 9, "fills": ["#15803D"], "fontStyle": "Bold"}
    })

    # Student Row 2 (Anomaly / Perlu Verifikasi)
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Row 2 Box",
        "x": 24, "y": 228, "width": 342, "height": 84,
        "props": {"fills": ["#FFFBEB"], "cornerRadius": 12, "strokes": ["#FDE68A"], "strokeWeight": 1.5}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 2 Name",
        "text": "Rahmat Hidayat (2108107010044)", "x": 40, "y": 242,
        "props": {"fontSize": 13, "fills": ["#92400E"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 2 Anomaly Info",
        "text": "Anomali: Koordinat identik dalam selang <5s", "x": 40, "y": 264,
        "props": {"fontSize": 11, "fills": ["#B45309"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 2 Note",
        "text": "Ditandai perlu verifikasi dosen/prodi (tidak langsung ditolak)", "x": 40, "y": 282,
        "props": {"fontSize": 10, "fills": ["#78350F"], "fontStyle": "Regular"}
    })
    # Status Pill Anomaly
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Row 2 Pill",
        "x": 260, "y": 244, "width": 90, "height": 22,
        "props": {"fills": ["#FEF3C7"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Row 2 Pill Text",
        "text": "VERIFIKASI", "x": 272, "y": 249,
        "props": {"fontSize": 9, "fills": ["#92400E"], "fontStyle": "Bold"}
    })

    # Bottom Sheet Preview: Dialog Ubah Status oleh Dosen (Wajib Alasan)
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Modal Sheet Container",
        "x": 24, "y": 328, "width": 342, "height": 330,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 16, "strokes": ["#0F6B5C"], "strokeWeight": 1.5}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Sheet Title",
        "text": "Ubah Status Presensi (Transparan & Wajib Alasan)", "x": 40, "y": 348,
        "props": {"fontSize": 13, "fills": ["#1E1E2D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Sheet Subtitle",
        "text": "Status awal QR tersimpan permanen. Mahasiswa akan menerima notifikasi bukti perubahan.", "x": 40, "y": 372,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Status Selector row
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Status Chip Izin",
        "x": 40, "y": 412, "width": 80, "height": 32,
        "props": {"fills": ["#EFF6FF"], "cornerRadius": 8, "strokes": ["#3B82F6"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Chip Izin Text",
        "text": "Izin", "x": 68, "y": 420,
        "props": {"fontSize": 12, "fills": ["#1D4ED8"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Status Chip Sakit",
        "x": 130, "y": 412, "width": 80, "height": 32,
        "props": {"fills": ["#FFFBEB"], "cornerRadius": 8, "strokes": ["#F59E0B"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Chip Sakit Text",
        "text": "Sakit", "x": 156, "y": 420,
        "props": {"fontSize": 12, "fills": ["#B45309"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Status Chip Alpha",
        "x": 220, "y": 412, "width": 80, "height": 32,
        "props": {"fills": ["#FEF2F2"], "cornerRadius": 8, "strokes": ["#EF4444"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Chip Alpha Text",
        "text": "Alpha", "x": 246, "y": 420,
        "props": {"fontSize": 12, "fills": ["#B91C1C"], "fontStyle": "Bold"}
    })

    # Mandatory reason input
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Reason Label",
        "text": "Alasan Perubahan Status (Wajib Minimal 5 Karakter):", "x": 40, "y": 460,
        "props": {"fontSize": 11, "fills": ["#1E1E2D"], "fontStyle": "SemiBold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Reason Input Box",
        "x": 40, "y": 480, "width": 310, "height": 48,
        "props": {"fills": ["#F8FAFC"], "cornerRadius": 10, "strokes": ["#CBD5E1"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Reason Input Value",
        "text": "Surat dokter diserahkan via prodi jam 09.00", "x": 52, "y": 496,
        "props": {"fontSize": 12, "fills": ["#1E1E2D"], "fontStyle": "Medium"}
    })

    # Save button
    fc.tool("create_node", {
        "type": "rectangle", "parent": s5, "name": "Btn Save Audit",
        "x": 40, "y": 546, "width": 310, "height": 46,
        "props": {"fills": ["#0F6B5C"], "cornerRadius": 10}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Btn Save Audit Text",
        "text": "Simpan Perubahan & Catat Rantai SHA-256", "x": 62, "y": 560,
        "props": {"fontSize": 13, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s5, "name": "Audit Hash Footnote",
        "text": "Hash chaining append-only mendeteksi perubahan diam-diam", "x": 56, "y": 606,
        "props": {"fontSize": 10, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Save to file
    out_path = "d:/flutter/hadirumuslim/hadirumuslim_ui.figcraft"
    print(f"Saving design file to: {out_path}...")
    fc.save(out_path)
    fc.close()
    print("UI Design generation completed successfully!")

if __name__ == "__main__":
    create_ui()


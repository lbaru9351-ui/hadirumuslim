#!/usr/bin/env python3
"""
Generate Dedicated UI Designs for 3 Admin Tiers in FigCraft Desktop:
1. Admin Program Studi (Informatika) - Ocean Blue
2. Admin Fakultas (Fakultas Ilmu Komputer) - Royal Violet
3. Admin Universitas (BAA / Rektorat) - Teal Islami Almuslim
"""

import os
import sys
from figcraft_mcp.client import FigCraftLive

def create_admin_ui():
    fc = FigCraftLive(step_delay=0.01)
    print("Connected to FigCraft Engine. Initializing 3 Admin Tiers Design...")

    SW, SH = 390, 844
    GAP = 60

    screens_config = [
        {"name": "Admin 1 - Admin Prodi (Informatika)", "x": 0, "y": 0, "bg": "#F8FAFC"},
        {"name": "Admin 2 - Admin Fakultas (FIK)", "x": (SW + GAP) * 1, "y": 0, "bg": "#FAF5FF"},
        {"name": "Admin 3 - Admin Universitas (BAA)", "x": (SW + GAP) * 2, "y": 0, "bg": "#F0FDF4"},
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
            "props": {"fills": [sc["bg"]]}
        })
        screen_ids.append(sf["id"])
        fc.register_frame_origin(sf["id"], sc["x"], sc["y"])

    # =============================================================
    # SCREEN 1: ADMIN PROGRAM STUDI (INFORMATIKA)
    # Theme: Ocean Blue (#0284C7), Focused on Student Care, KRS, & Disputes
    # =============================================================
    s1 = screen_ids[0]
    print("Building Screen 1 (Admin Prodi)...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#0284C7"]}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Header Tag",
        "text": "PORTAL OPERASIONAL PROGRAM STUDI", "x": 20, "y": 36,
        "props": {"fontSize": 10, "fills": ["#BAE6FD"], "fontStyle": "Bold", "letterSpacing": "1.5%"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Header Title",
        "text": "Admin Prodi Informatika", "x": 20, "y": 52,
        "props": {"fontSize": 17, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Scope Banner
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Scope Card",
        "x": 20, "y": 96, "width": 350, "height": 56,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Scope Badge",
        "x": 32, "y": 108, "width": 78, "height": 22,
        "props": {"fills": ["#E0F2FE"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Scope Badge Text",
        "text": "PRODI (S1)", "x": 42, "y": 113,
        "props": {"fontSize": 9, "fills": ["#0284C7"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Scope Text",
        "text": "Operator Prodi: H. Ramadhan, S.Kom.", "x": 118, "y": 110,
        "props": {"fontSize": 12, "fills": ["#1E293B"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Scope Wewenang",
        "text": "Wewenang: Kelas 16 Pertemuan, Reset HP, & Sanggahan Mhs", "x": 32, "y": 134,
        "props": {"fontSize": 10, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # 4 Quick Action Metric Cards
    # Metric 1: Sanggahan
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Card Sanggahan",
        "x": 20, "y": 162, "width": 168, "height": 76,
        "props": {"fills": ["#FFFBEB"], "cornerRadius": 12, "strokes": ["#FDE68A"], "strokeWeight": 1.2}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sanggahan Label",
        "text": "Sanggahan Pending", "x": 32, "y": 174,
        "props": {"fontSize": 11, "fills": ["#B45309"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sanggahan Val",
        "text": "1 Sanggahan", "x": 32, "y": 194,
        "props": {"fontSize": 16, "fills": ["#D97706"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sanggahan Action",
        "text": "Perlu Ditinjau Hari Ini →", "x": 32, "y": 216,
        "props": {"fontSize": 10, "fills": ["#92400E"], "fontStyle": "SemiBold"}
    })

    # Metric 2: Reset HP
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Card Reset HP",
        "x": 202, "y": 162, "width": 168, "height": 76,
        "props": {"fills": ["#F0F9FF"], "cornerRadius": 12, "strokes": ["#BAE6FD"], "strokeWeight": 1.2}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Reset Label",
        "text": "Reset Kunci Perangkat", "x": 214, "y": 174,
        "props": {"fontSize": 11, "fills": ["#0369A1"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Reset Val",
        "text": "3 Permintaan", "x": 214, "y": 194,
        "props": {"fontSize": 16, "fills": ["#0284C7"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Reset Action",
        "text": "Mahasiswa Ganti HP →", "x": 214, "y": 216,
        "props": {"fontSize": 10, "fills": ["#075985"], "fontStyle": "SemiBold"}
    })

    # Section 1: Antrean Sanggahan Mahasiswa (High Priority Two-Way Protection)
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sec 1 Title",
        "text": "PENINJAUAN SANGGAHAN MAHASISWA (DUAL-PARTY)", "x": 20, "y": 252,
        "props": {"fontSize": 11, "fills": ["#475569"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Dispute Box",
        "x": 20, "y": 272, "width": 350, "height": 220,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 14, "strokes": ["#F59E0B"], "strokeWeight": 1.5}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Dispute Mhs",
        "text": "M. Hafizh (NPM: 2108107010042)", "x": 34, "y": 288,
        "props": {"fontSize": 13, "fills": ["#0F172A"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Dispute Matkul",
        "text": "Pemrograman Mobile (Kelas A) • Sesi 12", "x": 34, "y": 308,
        "props": {"fontSize": 11, "fills": ["#475569"], "fontStyle": "Regular"}
    })
    # Digital Proof Pill
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Proof Box",
        "x": 34, "y": 328, "width": 322, "height": 30,
        "props": {"fills": ["#F8FAFC"], "cornerRadius": 6, "strokes": ["#CBD5E1"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Proof Code Show",
        "text": "Kode Bukti: ALM-A82F-9C14-E7B2 (SHA-256 Valid)", "x": 44, "y": 336,
        "props": {"fontSize": 11, "fills": ["#0284C7"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Dispute Detail 1",
        "text": "Perubahan oleh Dosen: HADIR → IZIN", "x": 34, "y": 368,
        "props": {"fontSize": 11, "fills": ["#B45309"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Dispute Detail 2",
        "text": "Alasan Sanggahan: 'Saya hadir di Lab 2 dan memiliki kode bukti QR valid.'", "x": 34, "y": 388,
        "props": {"fontSize": 11, "fills": ["#334155"], "fontStyle": "Regular"}
    })
    # Action buttons: Tolak & Pulihkan
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Btn Reject",
        "x": 34, "y": 432, "width": 140, "height": 40,
        "props": {"fills": ["#F1F5F9"], "cornerRadius": 8}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Btn Reject Text",
        "text": "Tolak Sanggahan", "x": 58, "y": 444,
        "props": {"fontSize": 12, "fills": ["#64748B"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Btn Accept",
        "x": 184, "y": 432, "width": 172, "height": 40,
        "props": {"fills": ["#0284C7"], "cornerRadius": 8}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Btn Accept Text",
        "text": "Pulihkan Status Hadir", "x": 204, "y": 444,
        "props": {"fontSize": 12, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Section 2: Reset Kunci Perangkat
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Sec 2 Title",
        "text": "PERMINTAAN RESET PERANGKAT HP (DEVICE BINDING)", "x": 20, "y": 510,
        "props": {"fontSize": 11, "fills": ["#475569"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Reset Box",
        "x": 20, "y": 530, "width": 350, "height": 86,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Reset Mhs Name",
        "text": "Cut Sarah (NPM: 2108107010043)", "x": 34, "y": 544,
        "props": {"fontSize": 13, "fills": ["#0F172A"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Reset Device Reason",
        "text": "Alasan: Ganti HP baru karena layar HP lama pecah", "x": 34, "y": 564,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Btn Do Reset",
        "x": 34, "y": 582, "width": 120, "height": 24,
        "props": {"fills": ["#E0F2FE"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Btn Do Reset Text",
        "text": "Reset Kunci HP →", "x": 48, "y": 587,
        "props": {"fontSize": 10, "fills": ["#0369A1"], "fontStyle": "Bold"}
    })

    # Bottom Nav
    fc.tool("create_node", {
        "type": "rectangle", "parent": s1, "name": "Bottom Nav Bar",
        "x": 0, "y": SH - 68, "width": SW, "height": 68,
        "props": {"fills": ["#FFFFFF"], "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Nav 1",
        "text": "Operasional", "x": 28, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#0284C7"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Nav 2",
        "text": "KRS & Kelas", "x": 118, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Nav 3",
        "text": "Sanggahan (1)", "x": 210, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#D97706"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s1, "name": "Nav 4",
        "text": "Profil Prodi", "x": 308, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })


    # =============================================================
    # SCREEN 2: ADMIN FAKULTAS (FAKULTAS ILMU KOMPUTER)
    # Theme: Royal Violet (#7C3AED), Focused on Labs, Rooms, & Cross-Prodi
    # =============================================================
    s2 = screen_ids[1]
    print("Building Screen 2 (Admin Fakultas)...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#7C3AED"]}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Header Tag Fak",
        "text": "DEKANAT & TATA USAHA FAKULTAS", "x": 20, "y": 36,
        "props": {"fontSize": 10, "fills": ["#DDD6FE"], "fontStyle": "Bold", "letterSpacing": "1.5%"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Header Title Fak",
        "text": "Admin Fakultas Ilmu Komputer", "x": 20, "y": 52,
        "props": {"fontSize": 17, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Scope Banner
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Scope Card Fak",
        "x": 20, "y": 96, "width": 350, "height": 56,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Scope Badge Fak",
        "x": 32, "y": 108, "width": 86, "height": 22,
        "props": {"fills": ["#F3E8FF"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Scope Badge Text Fak",
        "text": "FAKULTAS (FIK)", "x": 38, "y": 113,
        "props": {"fontSize": 9, "fills": ["#7C3AED"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Scope Text Fak",
        "text": "Tata Usaha FIK • Dekanat Gedung B", "x": 126, "y": 110,
        "props": {"fontSize": 12, "fills": ["#1E293B"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Scope Wewenang Fak",
        "text": "Wewenang: Lab Komputer, Monev Lintas Prodi & Ruang Kuliah", "x": 32, "y": 134,
        "props": {"fontSize": 10, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # 4 Faculty KPI Cards
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Fak KPI 1",
        "x": 20, "y": 162, "width": 168, "height": 76,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "KPI 1 Label",
        "text": "Total Mhs FIK", "x": 32, "y": 174,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "KPI 1 Val",
        "text": "640 Mhs", "x": 32, "y": 194,
        "props": {"fontSize": 17, "fills": ["#7C3AED"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "KPI 1 Sub",
        "text": "Prodi IF & SI Aktif", "x": 32, "y": 216,
        "props": {"fontSize": 10, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })

    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Fak KPI 2",
        "x": 202, "y": 162, "width": 168, "height": 76,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "KPI 2 Label",
        "text": "Kehadiran Fakultas", "x": 214, "y": 174,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "KPI 2 Val",
        "text": "89.6%", "x": 214, "y": 194,
        "props": {"fontSize": 17, "fills": ["#15803D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "KPI 2 Sub",
        "text": "+2.4% di atas target", "x": 214, "y": 216,
        "props": {"fontSize": 10, "fills": ["#16A34A"], "fontStyle": "Bold"}
    })

    # Section 1: Monitoring Lintas Prodi (FIK)
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Fak Sec 1",
        "text": "PERBANDINGAN KEHADIRAN LINTAS PRODI (FIK)", "x": 20, "y": 252,
        "props": {"fontSize": 11, "fills": ["#475569"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Prodi Card 1",
        "x": 20, "y": 272, "width": 350, "height": 66,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Prodi 1 Name",
        "text": "S1 Informatika", "x": 34, "y": 286,
        "props": {"fontSize": 13, "fills": ["#0F172A"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Prodi 1 Stat",
        "text": "420 Mahasiswa • 14 Kelas Aktif", "x": 34, "y": 308,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Prodi 1 Pct",
        "text": "91.2%", "x": 312, "y": 286,
        "props": {"fontSize": 15, "fills": ["#15803D"], "fontStyle": "Bold"}
    })

    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Prodi Card 2",
        "x": 20, "y": 346, "width": 350, "height": 66,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Prodi 2 Name",
        "text": "S1 Sistem Informasi", "x": 34, "y": 360,
        "props": {"fontSize": 13, "fills": ["#0F172A"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Prodi 2 Stat",
        "text": "220 Mahasiswa • 8 Kelas Aktif", "x": 34, "y": 382,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Prodi 2 Pct",
        "text": "88.0%", "x": 312, "y": 360,
        "props": {"fontSize": 15, "fills": ["#7C3AED"], "fontStyle": "Bold"}
    })

    # Section 2: Monitoring Laboratorium & Ruang Kuliah
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Fak Sec 2",
        "text": "MONITORING FASILITAS LAB & GEOFENCING FAKULTAS", "x": 20, "y": 428,
        "props": {"fontSize": 11, "fills": ["#475569"], "fontStyle": "Bold"}
    })
    # Lab 2
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Lab Box 1",
        "x": 20, "y": 448, "width": 350, "height": 72,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Lab 1 Name",
        "text": "Lab Komputer 2 (Gedung B Lantai 2)", "x": 34, "y": 462,
        "props": {"fontSize": 13, "fills": ["#0F172A"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Lab 1 GPS",
        "text": "Geofence 15m • GPS: 5.2048° N, 96.7025° E", "x": 34, "y": 484,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Lab 1 Status Pill",
        "x": 272, "y": 462, "width": 86, "height": 22,
        "props": {"fills": ["#DCFCE7"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Lab 1 Status Text",
        "text": "• SESI AKTIF", "x": 284, "y": 467,
        "props": {"fontSize": 9, "fills": ["#15803D"], "fontStyle": "Bold"}
    })

    # Lab 1
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Lab Box 2",
        "x": 20, "y": 528, "width": 350, "height": 72,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Lab 2 Name",
        "text": "Lab Jaringan & IoT (Gedung B Lantai 3)", "x": 34, "y": 542,
        "props": {"fontSize": 13, "fills": ["#0F172A"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Lab 2 GPS",
        "text": "Geofence 15m • GPS: 5.2050° N, 96.7027° E", "x": 34, "y": 564,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Lab 2 Status Pill",
        "x": 272, "y": 542, "width": 86, "height": 22,
        "props": {"fills": ["#F1F5F9"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Lab 2 Status Text",
        "text": "TERSEDIA", "x": 290, "y": 547,
        "props": {"fontSize": 9, "fills": ["#64748B"], "fontStyle": "Bold"}
    })

    # Bottom Nav
    fc.tool("create_node", {
        "type": "rectangle", "parent": s2, "name": "Bottom Nav Bar Fak",
        "x": 0, "y": SH - 68, "width": SW, "height": 68,
        "props": {"fills": ["#FFFFFF"], "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Fak 1",
        "text": "Overview", "x": 30, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#7C3AED"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Fak 2",
        "text": "Lintas Prodi", "x": 120, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Fak 3",
        "text": "Ruang & Lab", "x": 218, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s2, "name": "Nav Fak 4",
        "text": "Profil Dekanat", "x": 302, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })


    # =============================================================
    # SCREEN 3: ADMIN UNIVERSITAS (BIRO AKADEMIK / BAA)
    # Theme: Teal Islami Almuslim (#0F6B5C), Macro Campus Policy & Calendar
    # =============================================================
    s3 = screen_ids[2]
    print("Building Screen 3 (Admin Universitas BAA)...")

    # App Bar
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "App Bar",
        "x": 0, "y": 0, "width": SW, "height": 84,
        "props": {"fills": ["#0F6B5C"]}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Header Tag Univ",
        "text": "BIRO ADMINISTRASI AKADEMIK (BAA)", "x": 20, "y": 36,
        "props": {"fontSize": 10, "fills": ["#A7F3D0"], "fontStyle": "Bold", "letterSpacing": "1.5%"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Header Title Univ",
        "text": "Admin Universitas Almuslim", "x": 20, "y": 52,
        "props": {"fontSize": 17, "fills": ["#FFFFFF"], "fontStyle": "Bold"}
    })

    # Scope Banner
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Scope Card Univ",
        "x": 20, "y": 96, "width": 350, "height": 56,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Scope Badge Univ",
        "x": 32, "y": 108, "width": 96, "height": 22,
        "props": {"fills": ["#E6F4EA"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Scope Badge Text Univ",
        "text": "UNIVERSITAS (BAA)", "x": 36, "y": 113,
        "props": {"fontSize": 8.5, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Scope Text Univ",
        "text": "Rektorat • Kepala BAA Universitas", "x": 136, "y": 110,
        "props": {"fontSize": 12, "fills": ["#1E293B"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Scope Wewenang Univ",
        "text": "Wewenang: Kalender Master, Akun Admin Fak/Prodi, & Audit SHA-256", "x": 32, "y": 134,
        "props": {"fontSize": 10, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # 4 Macro Campus KPI Cards
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Univ KPI 1",
        "x": 20, "y": 162, "width": 168, "height": 76,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "UKPI 1 Label",
        "text": "Total Mahasiswa", "x": 32, "y": 174,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "UKPI 1 Val",
        "text": "3.420 Mhs", "x": 32, "y": 194,
        "props": {"fontSize": 17, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "UKPI 1 Sub",
        "text": "6 Fakultas • 24 Prodi", "x": 32, "y": 216,
        "props": {"fontSize": 10, "fills": ["#94A3B8"], "fontStyle": "Regular"}
    })

    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Univ KPI 2",
        "x": 202, "y": 162, "width": 168, "height": 76,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "UKPI 2 Label",
        "text": "Kehadiran Global", "x": 214, "y": 174,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "UKPI 2 Val",
        "text": "91.4%", "x": 214, "y": 194,
        "props": {"fontSize": 17, "fills": ["#15803D"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "UKPI 2 Sub",
        "text": "Audit SHA-256 Terverifikasi", "x": 214, "y": 216,
        "props": {"fontSize": 10, "fills": ["#16A34A"], "fontStyle": "Bold"}
    })

    # Section 1: Kalender Akademik Master BAA
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Univ Sec 1",
        "text": "KALENDER AKADEMIK MASTER BAA (SEMESTER AKTIF)", "x": 20, "y": 252,
        "props": {"fontSize": 11, "fills": ["#475569"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Cal Box 1",
        "x": 20, "y": 272, "width": 350, "height": 66,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#0F6B5C"], "strokeWeight": 1.5}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Cal 1 Name",
        "text": "Masa Perkuliahan Efektif (16 Pertemuan)", "x": 34, "y": 286,
        "props": {"fontSize": 13, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Cal 1 Dates",
        "text": "01 September 2026 – 18 Desember 2026", "x": 34, "y": 308,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Cal 1 Pill",
        "x": 290, "y": 286, "width": 66, "height": 22,
        "props": {"fills": ["#DCFCE7"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Cal 1 Pill Text",
        "text": "AKTIF", "x": 308, "y": 291,
        "props": {"fontSize": 9, "fills": ["#15803D"], "fontStyle": "Bold"}
    })

    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Cal Box 2",
        "x": 20, "y": 346, "width": 350, "height": 66,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Cal 2 Name",
        "text": "Ujian Akhir Semester (UAS Ganjil)", "x": 34, "y": 360,
        "props": {"fontSize": 13, "fills": ["#0F172A"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Cal 2 Dates",
        "text": "22 Desember 2026 – 30 Desember 2026", "x": 34, "y": 382,
        "props": {"fontSize": 11, "fills": ["#64748B"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Cal 2 Pill",
        "x": 280, "y": 360, "width": 76, "height": 22,
        "props": {"fills": ["#EFF6FF"], "cornerRadius": 6}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Cal 2 Pill Text",
        "text": "MENDATANG", "x": 288, "y": 365,
        "props": {"fontSize": 8.5, "fills": ["#2563EB"], "fontStyle": "Bold"}
    })

    # Section 2: Keamanan & Integritas Kriptografis
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Univ Sec 2",
        "text": "STATUS AUDIT INTEGRITAS KRIPTOGRAFIS UNIVERSITAS", "x": 20, "y": 428,
        "props": {"fontSize": 11, "fills": ["#475569"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Audit Box",
        "x": 20, "y": 448, "width": 350, "height": 92,
        "props": {"fills": ["#FFFFFF"], "cornerRadius": 12, "strokes": ["#0F6B5C"], "strokeWeight": 1.2}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Audit Title",
        "text": "Rantai Hash SHA-256 Append-Only (Blok #481)", "x": 34, "y": 464,
        "props": {"fontSize": 13, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Audit Desc",
        "text": "Seluruh riwayat kehadiran, pengubahan status dosen, dan sanggahan mahasiswa terikat rantai kriptografis utuh tanpa kebocoran.", "x": 34, "y": 486,
        "props": {"fontSize": 11, "fills": ["#475569"], "fontStyle": "Regular"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Audit Hash Mini",
        "text": "Root Hash: 9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08", "x": 34, "y": 522,
        "props": {"fontSize": 9, "fills": ["#64748B"], "fontStyle": "Regular"}
    })

    # Bottom Nav Univ
    fc.tool("create_node", {
        "type": "rectangle", "parent": s3, "name": "Bottom Nav Bar Univ",
        "x": 0, "y": SH - 68, "width": SW, "height": 68,
        "props": {"fills": ["#FFFFFF"], "strokes": ["#E2E8F0"], "strokeWeight": 1}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Nav Univ 1",
        "text": "Dashboard", "x": 30, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#0F6B5C"], "fontStyle": "Bold"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Nav Univ 2",
        "text": "Fakultas (6)", "x": 120, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Nav Univ 3",
        "text": "Kalender BAA", "x": 212, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })
    fc.tool("create_node", {
        "type": "text", "parent": s3, "name": "Nav Univ 4",
        "text": "Audit SHA", "x": 312, "y": SH - 36,
        "props": {"fontSize": 11, "fills": ["#8F92A1"], "fontStyle": "Medium"}
    })

    # Save to file
    out_path = "d:/flutter/hadirumuslim/hadirumuslim_admin_ui.figcraft"
    print(f"Saving 3 Admin Tiers design to: {out_path}...")
    fc.save(out_path)
    fc.close()
    print("3 Admin Tiers UI Design generation completed successfully!")

if __name__ == "__main__":
    create_admin_ui()

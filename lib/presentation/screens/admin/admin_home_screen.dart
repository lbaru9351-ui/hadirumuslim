import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:intl/intl.dart';
import 'package:provider/provider.dart';
import '../../../core/constants/colors.dart';
import '../../../core/constants/dimensions.dart';
import '../../../data/models/course_model.dart';
import '../../../data/models/user_model.dart';
import '../../../data/models/academic_calendar_model.dart';
import '../../../data/models/attendance_model.dart';
import '../../../data/repositories/attendance_repository.dart';
import '../../providers/auth_provider.dart';
import '../auth/login_screen.dart';

class AdminHomeScreen extends StatefulWidget {
  const AdminHomeScreen({super.key});

  @override
  State<AdminHomeScreen> createState() => _AdminHomeScreenState();
}

class _AdminHomeScreenState extends State<AdminHomeScreen> with SingleTickerProviderStateMixin {
  late TabController _tabController;

  // Filter State
  String _selectedFakultasFilter = 'Semua';
  String _selectedProdiFilter = 'Semua';
  String _selectedRoleFilter = 'Semua';

  // Matkul Search & Filter State
  final TextEditingController _courseSearchController = TextEditingController();
  String _selectedDayFilter = 'Semua';

  // Ruang & Radius Search & Filter State
  final TextEditingController _roomSearchController = TextEditingController();
  String _selectedRoomTypeFilter = 'Semua';

  // Verifikasi Bukti Presensi State
  final TextEditingController _proofVerifyController = TextEditingController();
  Map<String, dynamic>? _proofVerificationResult;

  @override
  void initState() {
    super.initState();
    _tabController = TabController(length: 5, vsync: this);
  }

  @override
  void dispose() {
    _tabController.dispose();
    _proofVerifyController.dispose();
    _courseSearchController.dispose();
    _roomSearchController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthProvider>();
    final adminUser = auth.currentUser;
    final repo = context.read<AttendanceRepository>();

    if (adminUser == null) {
      return const Center(child: CircularProgressIndicator());
    }

    final adminScope = adminUser.adminScope ?? AdminScope.prodi;
    final isUniv = adminScope == AdminScope.universitas;
    final isFak = adminScope == AdminScope.fakultas;
    final isProdi = adminScope == AdminScope.prodi;

    // Scope Theme Color: Univ = Teal (#0F6B5C), Fak = Royal Violet (#7C3AED), Prodi = Ocean Blue (#0284C7)
    final scopeThemeColor = isUniv
        ? const Color(0xFF0F6B5C)
        : (isFak ? const Color(0xFF7C3AED) : const Color(0xFF0284C7));
    final scopeBgColor = isUniv
        ? const Color(0xFFE6F4EA)
        : (isFak ? const Color(0xFFF3E8FF) : const Color(0xFFE0F2FE));

    // Filter classes and users based on current admin's hierarchy
    final effectiveFakultas = isUniv
        ? _selectedFakultasFilter
        : (isFak ? adminUser.fakultas : adminUser.fakultas);
    final effectiveProdi = isUniv
        ? _selectedProdiFilter
        : (isFak ? _selectedProdiFilter : adminUser.prodi);

    final filteredUsers = repo.getAllUsers().where((u) {
      if (_selectedRoleFilter != 'Semua' && u.role.displayName != _selectedRoleFilter) {
        return false;
      }
      if (!isUniv) {
        if (isFak && u.fakultas != adminUser.fakultas && u.adminScope != AdminScope.universitas) {
          return false;
        }
        if (isProdi &&
            u.prodi != adminUser.prodi &&
            u.adminScope != AdminScope.universitas &&
            u.adminScope != AdminScope.fakultas) {
          return false;
        }
      } else {
        if (effectiveFakultas != 'Semua' && u.fakultas != effectiveFakultas && u.adminScope != AdminScope.universitas) {
          return false;
        }
        if (effectiveProdi != 'Semua' && u.prodi != effectiveProdi && u.adminScope != AdminScope.universitas) {
          return false;
        }
      }
      return true;
    }).toList();

    final filteredClasses = repo.getAllClasses().where((c) {
      if (isProdi && c.prodi != adminUser.prodi) return false;
      if (isFak && c.fakultas != adminUser.fakultas) return false;
      if (isUniv) {
        if (effectiveFakultas != 'Semua' && c.fakultas != effectiveFakultas) return false;
        if (effectiveProdi != 'Semua' && c.prodi != effectiveProdi) return false;
      }
      return true;
    }).toList();

    final events = repo.getAcademicCalendar();
    final pendingDisputes = repo.getPendingDisputes();

    return Scaffold(
      backgroundColor: AppColors.background,
      appBar: AppBar(
        backgroundColor: Colors.white,
        elevation: 0,
        title: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              isUniv
                  ? 'Biro Administrasi Akademik (BAA)'
                  : (isFak ? 'Dekanat ${adminUser.fakultas}' : 'Program Studi ${adminUser.prodi}'),
              style: TextStyle(fontWeight: FontWeight.w700, fontSize: 16, color: scopeThemeColor),
            ),
            Text(
              '${adminScope.displayName} • Universitas Almuslim',
              style: const TextStyle(fontSize: 11, color: AppColors.textSecondary, fontWeight: FontWeight.w500),
            ),
          ],
        ),
        actions: [
          IconButton(
            icon: const Icon(Icons.logout_rounded, color: AppColors.textSecondary),
            tooltip: 'Keluar',
            onPressed: () {
              auth.logout();
              Navigator.of(context).pushAndRemoveUntil(
                MaterialPageRoute(builder: (_) => const LoginScreen()),
                (route) => false,
              );
            },
          ),
        ],
        bottom: TabBar(
          controller: _tabController,
          isScrollable: true,
          labelColor: scopeThemeColor,
          indicatorColor: scopeThemeColor,
          indicatorWeight: 3,
          unselectedLabelColor: AppColors.textSecondary,
          labelStyle: const TextStyle(fontWeight: FontWeight.w700, fontSize: 12),
          unselectedLabelStyle: const TextStyle(fontWeight: FontWeight.w500, fontSize: 12),
          tabs: [
            Tab(
              icon: const Icon(Icons.people_alt_rounded, size: 18),
              text: 'Pengguna (${filteredUsers.length})',
            ),
            Tab(
              icon: const Icon(Icons.menu_book_rounded, size: 18),
              text: 'Matkul & KRS (${filteredClasses.length})',
            ),
            Tab(
              icon: const Icon(Icons.calendar_month_rounded, size: 18),
              text: 'Kalender (${events.length})',
            ),
            Tab(
              icon: const Icon(Icons.meeting_room_rounded, size: 18),
              text: 'Ruang & Radius',
            ),
            Tab(
              icon: Icon(
                pendingDisputes.isNotEmpty ? Icons.notification_important_rounded : Icons.verified_user_rounded,
                size: 18,
                color: pendingDisputes.isNotEmpty ? Colors.amber.shade800 : null,
              ),
              text: 'Sanggahan & Bukti (${pendingDisputes.length})',
            ),
          ],
        ),
      ),
      body: Column(
        children: [
          // Banner Tingkat Wewenang (Modern Flat & Bersih)
          _buildScopeBanner(adminUser, adminScope, scopeThemeColor, scopeBgColor),

          // Executive KPI Grid Dinamis Sesuai Scope
          _buildExecutiveKpiSection(
            admin: adminUser,
            scope: adminScope,
            users: filteredUsers,
            classes: filteredClasses,
            events: events,
            pendingDisputes: pendingDisputes,
            themeColor: scopeThemeColor,
            bgColor: scopeBgColor,
          ),

          // Konten Tab
          Expanded(
            child: TabBarView(
              controller: _tabController,
              children: [
                // Tab 1: Akun Pengguna & Filter
                _buildUserManagementTab(context, adminUser, filteredUsers, repo),

                // Tab 2: Mata Kuliah, Dosen Pengampu & KRS
                _buildCourseManagementTab(context, adminUser, filteredClasses, repo),

                // Tab 3: Kalender Akademik Master
                _buildCalendarTab(context, adminUser, events, repo),

                // Tab 4: Pengaturan Lokasi & Radius Ruang
                _buildRoomLocationTab(context, adminUser, filteredClasses, repo),

                // Tab 5: Verifikasi Bukti Digital & Peninjauan Sanggahan Mahasiswa
                _buildDisputesAndVerificationTab(context, adminUser, pendingDisputes, repo),
              ],
            ),
          ),
        ],
      ),
    );
  }

  // Banner Identitas & Batas Wewenang Admin
  Widget _buildScopeBanner(UserModel admin, AdminScope scope, Color scopeColor, Color scopeBg) {
    IconData scopeIcon;
    String scopeDesc;

    switch (scope) {
      case AdminScope.universitas:
        scopeIcon = Icons.account_balance_rounded;
        scopeDesc = 'Wewenang BAA: Kalender Master, Akun Admin Fak/Prodi, & Kebijakan Kampus';
        break;
      case AdminScope.fakultas:
        scopeIcon = Icons.domain_rounded;
        scopeDesc = 'Wewenang Fakultas: Ruang Kuliah/Lab, Pemantauan Dosen Fakultas & Monev Kelas';
        break;
      case AdminScope.prodi:
        scopeIcon = Icons.apartment_rounded;
        scopeDesc = 'Wewenang Prodi: Kurikulum, Kelas 16 Pertemuan, Plotting KRS & Reset HP Mahasiswa';
        break;
    }

    return Container(
      width: double.infinity,
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
      decoration: BoxDecoration(
        color: Colors.white,
        border: const Border(bottom: BorderSide(color: AppColors.border, width: 1)),
      ),
      child: Row(
        children: [
          Container(
            padding: const EdgeInsets.all(8),
            decoration: BoxDecoration(
              color: scopeBg,
              borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
            ),
            child: Icon(scopeIcon, size: 20, color: scopeColor),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Flexible(
                      child: Text(
                        admin.name,
                        style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 13),
                        overflow: TextOverflow.ellipsis,
                      ),
                    ),
                    const SizedBox(width: 6),
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                      decoration: BoxDecoration(
                        color: scopeBg,
                        borderRadius: BorderRadius.circular(4),
                      ),
                      child: Text(
                        scope.badgeLabel,
                        style: TextStyle(fontSize: 10, fontWeight: FontWeight.w700, color: scopeColor),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 2),
                Text(
                  scopeDesc,
                  style: const TextStyle(fontSize: 11, color: AppColors.textSecondary),
                  overflow: TextOverflow.ellipsis,
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }

  // Executive KPI Section Sesuai Tingkat Admin (Prodi, Fak, Universitas)
  Widget _buildExecutiveKpiSection({
    required UserModel admin,
    required AdminScope scope,
    required List<UserModel> users,
    required List<CourseClassModel> classes,
    required List<AcademicEventModel> events,
    required List<AttendanceModel> pendingDisputes,
    required Color themeColor,
    required Color bgColor,
  }) {
    final mhsCount = users.where((u) => u.role == UserRole.mahasiswa).length;
    final dosenCount = users.where((u) => u.role == UserRole.dosen).length;
    final boundDevicesCount = users.where((u) => u.role == UserRole.mahasiswa && u.isDeviceBound).length;

    if (scope == AdminScope.prodi) {
      // ADMIN PRODI: Fokus Operasional KRS, Reset HP, dan Sanggahan Mahasiswa
      return Container(
        color: Colors.white,
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
        child: Column(
          children: [
            // Urgent dispute alert jika ada sanggahan pending
            if (pendingDisputes.isNotEmpty) ...[
              InkWell(
                onTap: () => _tabController.animateTo(4),
                borderRadius: BorderRadius.circular(8),
                child: Container(
                  margin: const EdgeInsets.only(bottom: 8),
                  padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
                  decoration: BoxDecoration(
                    color: const Color(0xFFFFFBEB),
                    borderRadius: BorderRadius.circular(8),
                    border: Border.all(color: const Color(0xFFFDE68A)),
                  ),
                  child: Row(
                    children: [
                      const Icon(Icons.warning_amber_rounded, size: 18, color: Color(0xFFD97706)),
                      const SizedBox(width: 8),
                      Expanded(
                        child: Text(
                          'Terdapat ${pendingDisputes.length} sanggahan mahasiswa baru perlu ditinjau!',
                          style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: Color(0xFF92400E)),
                        ),
                      ),
                      const Text(
                        'Tinjau →',
                        style: TextStyle(fontSize: 11, fontWeight: FontWeight.w700, color: Color(0xFFD97706)),
                      ),
                    ],
                  ),
                ),
              ),
            ],
            Row(
              children: [
                _buildKpiCard(
                  label: 'Sanggahan Pending',
                  value: '${pendingDisputes.length}',
                  sub: pendingDisputes.isEmpty ? 'Semua Beres' : 'Perlu Respon',
                  valueColor: pendingDisputes.isNotEmpty ? const Color(0xFFD97706) : const Color(0xFF15803D),
                  bgColor: pendingDisputes.isNotEmpty ? const Color(0xFFFFFBEB) : const Color(0xFFF0FDF4),
                  onTap: () => _tabController.animateTo(4),
                ),
                const SizedBox(width: 8),
                _buildKpiCard(
                  label: 'Kunci Perangkat',
                  value: '$boundDevicesCount',
                  sub: 'HP Terikat Akun',
                  valueColor: themeColor,
                  bgColor: bgColor,
                  onTap: () => _tabController.animateTo(0),
                ),
                const SizedBox(width: 8),
                _buildKpiCard(
                  label: 'Kelas Prodi',
                  value: '${classes.length}',
                  sub: '16 Pertemuan',
                  valueColor: const Color(0xFF0F172A),
                  bgColor: const Color(0xFFF8FAFC),
                  onTap: () => _tabController.animateTo(1),
                ),
                const SizedBox(width: 8),
                _buildKpiCard(
                  label: 'Mahasiswa',
                  value: '$mhsCount',
                  sub: 'Aktif di Prodi',
                  valueColor: const Color(0xFF0F172A),
                  bgColor: const Color(0xFFF8FAFC),
                  onTap: () => _tabController.animateTo(0),
                ),
              ],
            ),
          ],
        ),
      );
    } else if (scope == AdminScope.fakultas) {
      // ADMIN FAKULTAS: Fokus Monitoring Lab, Ruang, Lintas Prodi, & Kepatuhan Kelas
      return Container(
        color: Colors.white,
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
        child: Row(
          children: [
            _buildKpiCard(
              label: 'Mahasiswa FIK',
              value: '$mhsCount',
              sub: 'Lintas Prodi',
              valueColor: themeColor,
              bgColor: bgColor,
              onTap: () => _tabController.animateTo(0),
            ),
            const SizedBox(width: 8),
            _buildKpiCard(
              label: 'Dosen Fakultas',
              value: '$dosenCount',
              sub: 'Pengampu Kelas',
              valueColor: const Color(0xFF0F172A),
              bgColor: const Color(0xFFF8FAFC),
              onTap: () => _tabController.animateTo(0),
            ),
            const SizedBox(width: 8),
            _buildKpiCard(
              label: 'Kelas Aktif',
              value: '${classes.length}',
              sub: 'Monev Kehadiran',
              valueColor: const Color(0xFF15803D),
              bgColor: const Color(0xFFF0FDF4),
              onTap: () => _tabController.animateTo(1),
            ),
            const SizedBox(width: 8),
            _buildKpiCard(
              label: 'Lab & Ruang',
              value: '6',
              sub: 'Radius Geofence',
              valueColor: const Color(0xFF0284C7),
              bgColor: const Color(0xFFE0F2FE),
              onTap: () => _tabController.animateTo(3),
            ),
          ],
        ),
      );
    } else {
      // ADMIN UNIVERSITAS (BAA): Fokus Makro Kampus, Kalender Master, & Integritas Kriptografis
      return Container(
        color: Colors.white,
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
        child: Row(
          children: [
            _buildKpiCard(
              label: 'Total Mahasiswa',
              value: '$mhsCount',
              sub: '6 Fakultas',
              valueColor: themeColor,
              bgColor: bgColor,
              onTap: () => _tabController.animateTo(0),
            ),
            const SizedBox(width: 8),
            _buildKpiCard(
              label: 'Total Dosen',
              value: '$dosenCount',
              sub: 'Aktif Mengajar',
              valueColor: const Color(0xFF0F172A),
              bgColor: const Color(0xFFF8FAFC),
              onTap: () => _tabController.animateTo(0),
            ),
            const SizedBox(width: 8),
            _buildKpiCard(
              label: 'Kalender BAA',
              value: '${events.length}',
              sub: 'Periode Master',
              valueColor: const Color(0xFF0284C7),
              bgColor: const Color(0xFFE0F2FE),
              onTap: () => _tabController.animateTo(2),
            ),
            const SizedBox(width: 8),
            _buildKpiCard(
              label: 'Integritas SHA',
              value: '100%',
              sub: 'Rantai Utuh',
              valueColor: const Color(0xFF15803D),
              bgColor: const Color(0xFFF0FDF4),
              onTap: () => _tabController.animateTo(4),
            ),
          ],
        ),
      );
    }
  }

  Widget _buildKpiCard({
    required String label,
    required String value,
    required String sub,
    required Color valueColor,
    required Color bgColor,
    required VoidCallback onTap,
  }) {
    return Expanded(
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
        child: Container(
          padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
          decoration: BoxDecoration(
            color: bgColor,
            borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
            border: Border.all(color: AppColors.border.withValues(alpha: 0.6)),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                label,
                style: const TextStyle(fontSize: 10, color: AppColors.textSecondary, fontWeight: FontWeight.w600),
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
              ),
              const SizedBox(height: 2),
              Text(
                value,
                style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: valueColor),
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
              ),
              const SizedBox(height: 2),
              Text(
                sub,
                style: const TextStyle(fontSize: 9, color: AppColors.textMuted, fontWeight: FontWeight.w500),
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
              ),
            ],
          ),
        ),
      ),
    );
  }

  // ----------------------------------------------------
  // TAB 1: MANAJEMEN AKUN PENGGUNA DENGAN FILTER HIRARKI
  // ----------------------------------------------------
  Widget _buildUserManagementTab(
    BuildContext context,
    UserModel currentAdmin,
    List<UserModel> users,
    AttendanceRepository repo,
  ) {
    final isUniv = currentAdmin.isAdminUniversitas;
    final isFak = currentAdmin.isAdminFakultas;

    return Scaffold(
      backgroundColor: Colors.transparent,
      floatingActionButton: FloatingActionButton.extended(
        backgroundColor: AppColors.primary,
        foregroundColor: Colors.white,
        elevation: 0,
        icon: const Icon(Icons.person_add_rounded, size: 18),
        label: const Text('Buat Akun Baru', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600)),
        onPressed: () => _showCreateUserDialog(context, currentAdmin, repo),
      ),
      body: ListView(
        padding: const EdgeInsets.all(AppDimensions.spaceMD),
        children: [
          // Filter Bar (Jika Admin Univ / Fak)
          if (isUniv || isFak) ...[
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
                border: Border.all(color: AppColors.border),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      const Icon(Icons.filter_list_rounded, size: 16, color: AppColors.textSecondary),
                      const SizedBox(width: 6),
                      const Text('Filter Data Wilayah & Peran', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700)),
                      const Spacer(),
                      if (_selectedFakultasFilter != 'Semua' || _selectedProdiFilter != 'Semua' || _selectedRoleFilter != 'Semua')
                        InkWell(
                          onTap: () {
                            setState(() {
                              _selectedFakultasFilter = 'Semua';
                              _selectedProdiFilter = 'Semua';
                              _selectedRoleFilter = 'Semua';
                            });
                          },
                          child: const Text('Reset', style: TextStyle(fontSize: 11, color: AppColors.primary, fontWeight: FontWeight.w600)),
                        ),
                    ],
                  ),
                  const SizedBox(height: 8),
                  Row(
                    children: [
                      if (isUniv) ...[
                        Expanded(
                          child: Container(
                            padding: const EdgeInsets.symmetric(horizontal: 6),
                            decoration: BoxDecoration(
                              color: AppColors.background,
                              borderRadius: BorderRadius.circular(6),
                              border: Border.all(color: AppColors.border),
                            ),
                            child: DropdownButtonHideUnderline(
                              child: DropdownButton<String>(
                                value: const ['Semua', 'Fakultas Ilmu Komputer', 'FKIP'].contains(_selectedFakultasFilter)
                                    ? _selectedFakultasFilter
                                    : 'Semua',
                                isDense: true,
                                style: const TextStyle(fontSize: 11, color: AppColors.textPrimary, fontWeight: FontWeight.w600),
                                items: const [
                                  DropdownMenuItem(value: 'Semua', child: Text('Semua Fak')),
                                  DropdownMenuItem(value: 'Fakultas Ilmu Komputer', child: Text('FIK')),
                                  DropdownMenuItem(value: 'FKIP', child: Text('FKIP')),
                                ],
                                onChanged: (val) {
                                  if (val != null) setState(() => _selectedFakultasFilter = val);
                                },
                              ),
                            ),
                          ),
                        ),
                        const SizedBox(width: 6),
                      ],
                      if (isUniv || isFak) ...[
                        Expanded(
                          child: Container(
                            padding: const EdgeInsets.symmetric(horizontal: 6),
                            decoration: BoxDecoration(
                              color: AppColors.background,
                              borderRadius: BorderRadius.circular(6),
                              border: Border.all(color: AppColors.border),
                            ),
                            child: DropdownButtonHideUnderline(
                              child: DropdownButton<String>(
                                value: const ['Semua', 'Informatika', 'Sistem Informasi', 'Pendidikan Matematika'].contains(_selectedProdiFilter)
                                    ? _selectedProdiFilter
                                    : 'Semua',
                                isDense: true,
                                style: const TextStyle(fontSize: 11, color: AppColors.textPrimary, fontWeight: FontWeight.w600),
                                items: const [
                                  DropdownMenuItem(value: 'Semua', child: Text('Semua Prodi')),
                                  DropdownMenuItem(value: 'Informatika', child: Text('IF')),
                                  DropdownMenuItem(value: 'Sistem Informasi', child: Text('SI')),
                                  DropdownMenuItem(value: 'Pendidikan Matematika', child: Text('Matematika')),
                                ],
                                onChanged: (val) {
                                  if (val != null) setState(() => _selectedProdiFilter = val);
                                },
                              ),
                            ),
                          ),
                        ),
                        const SizedBox(width: 6),
                      ],
                      Expanded(
                        child: Container(
                          padding: const EdgeInsets.symmetric(horizontal: 6),
                          decoration: BoxDecoration(
                            color: AppColors.background,
                            borderRadius: BorderRadius.circular(6),
                            border: Border.all(color: AppColors.border),
                          ),
                          child: DropdownButtonHideUnderline(
                            child: DropdownButton<String>(
                              value: const ['Semua', 'Mahasiswa', 'Dosen', 'Administrator'].contains(_selectedRoleFilter)
                                  ? _selectedRoleFilter
                                  : 'Semua',
                              isDense: true,
                              style: const TextStyle(fontSize: 11, color: AppColors.textPrimary, fontWeight: FontWeight.w600),
                              items: const [
                                DropdownMenuItem(value: 'Semua', child: Text('Semua Peran')),
                                DropdownMenuItem(value: 'Mahasiswa', child: Text('Mahasiswa')),
                                DropdownMenuItem(value: 'Dosen', child: Text('Dosen')),
                                DropdownMenuItem(value: 'Administrator', child: Text('Admin')),
                              ],
                              onChanged: (val) {
                                if (val != null) setState(() => _selectedRoleFilter = val);
                              },
                            ),
                          ),
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
            const SizedBox(height: AppDimensions.spaceMD),
          ],

          // Daftar Akun Pengguna
          ...users.map((user) {
            final isMahasiswa = user.role == UserRole.mahasiswa;
            final isDosen = user.role == UserRole.dosen;
            final isAdmin = user.role == UserRole.admin;

            String roleTag;
            Color roleColor;
            Color roleBg;

            if (isAdmin) {
              final scope = user.adminScope ?? AdminScope.prodi;
              roleTag = scope.badgeLabel;
              roleColor = scope == AdminScope.universitas
                  ? const Color(0xFF0F6B5C)
                  : (scope == AdminScope.fakultas ? const Color(0xFF6B21A8) : const Color(0xFF0284C7));
              roleBg = roleColor.withValues(alpha: 0.12);
            } else if (isDosen) {
              roleTag = 'Dosen Pengampu';
              roleColor = AppColors.info;
              roleBg = AppColors.infoBg;
            } else {
              roleTag = 'Mahasiswa (1 HP)';
              roleColor = AppColors.success;
              roleBg = AppColors.successBg;
            }

            return Container(
              margin: const EdgeInsets.only(bottom: AppDimensions.spaceMD),
              padding: const EdgeInsets.all(AppDimensions.spaceMD),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
                border: Border.all(color: AppColors.border),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Expanded(
                        child: Text(
                          user.name,
                          style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 14),
                        ),
                      ),
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                        decoration: BoxDecoration(
                          color: roleBg,
                          borderRadius: BorderRadius.circular(4),
                        ),
                        child: Text(
                          roleTag,
                          style: TextStyle(
                            fontSize: 10,
                            fontWeight: FontWeight.w700,
                            color: roleColor,
                          ),
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 4),
                  Text(
                    '${isMahasiswa ? "NPM" : isDosen ? "NIDN" : "Username"}: ${user.identifier} • ${user.prodi} (${user.fakultas})',
                    style: const TextStyle(fontSize: 12, color: AppColors.textSecondary),
                  ),
                  const SizedBox(height: 6),
                  Text(
                    'Perangkat Terikat (${user.boundDeviceIds.length}/${user.maxAllowedDevices}): ${user.boundDeviceIds.isEmpty ? "Belum Terikat" : user.boundDeviceIds.join(", ")}',
                    style: const TextStyle(fontSize: 11, color: AppColors.textMuted, fontFamily: 'monospace'),
                  ),

                  // Tombol Reset Perangkat (Wewenang Admin Prodi/Fak/Univ)
                  if (user.boundDeviceIds.isNotEmpty && !isAdmin) ...[
                    const SizedBox(height: AppDimensions.spaceSM),
                    Row(
                      mainAxisAlignment: MainAxisAlignment.end,
                      children: [
                        OutlinedButton.icon(
                          style: OutlinedButton.styleFrom(
                            foregroundColor: AppColors.error,
                            side: const BorderSide(color: AppColors.error, width: 1.0),
                            minimumSize: const Size(110, 32),
                            padding: const EdgeInsets.symmetric(horizontal: 10),
                          ),
                          icon: const Icon(Icons.phonelink_erase_rounded, size: 14),
                          label: const Text('Reset Perangkat (Lapis 2)', style: TextStyle(fontSize: 11, fontWeight: FontWeight.w600)),
                          onPressed: () {
                            repo.resetDeviceBinding(user.id);
                            setState(() {});
                            ScaffoldMessenger.of(context).showSnackBar(
                              SnackBar(
                                content: Text('Pengikatan perangkat ${user.name} berhasil di-reset'),
                                backgroundColor: AppColors.primary,
                              ),
                            );
                          },
                        ),
                      ],
                    ),
                  ],
                ],
              ),
            );
          }),
          const SizedBox(height: 60),
        ],
      ),
    );
  }

  // Dialog Buat Akun Baru (Sesuai Hirarki)
  void _showCreateUserDialog(
    BuildContext context,
    UserModel currentAdmin,
    AttendanceRepository repo,
  ) {
    final idController = TextEditingController();
    final nameController = TextEditingController();
    final emailController = TextEditingController();
    UserRole selectedRole = UserRole.mahasiswa;
    AdminScope selectedAdminScope = AdminScope.prodi;

    // Daftar Program Studi yang valid di dropdown
    final List<String> prodiOptions = [
      'Informatika',
      'Sistem Informasi',
      'Pendidikan Matematika',
      if (currentAdmin.isAdminUniversitas || currentAdmin.prodi.contains('BAA'))
        'Biro Administrasi Akademik (BAA)',
    ];

    String selectedProdi = prodiOptions.contains(currentAdmin.prodi)
        ? currentAdmin.prodi
        : 'Informatika';
    String selectedFakultas = selectedProdi == 'Biro Administrasi Akademik (BAA)'
        ? 'Universitas Almuslim'
        : (selectedProdi.contains('Matematika') ? 'FKIP' : 'Fakultas Ilmu Komputer');

    showDialog(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (context, setDialogState) => AlertDialog(
          shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(AppDimensions.radiusLG)),
          title: Text(
            'Buat Akun (${currentAdmin.adminScope?.displayName ?? "Admin"})',
            style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w700),
          ),
          content: SingleChildScrollView(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text('Peran Akun:', style: TextStyle(fontSize: 12, color: AppColors.textSecondary)),
                const SizedBox(height: 6),
                SegmentedButton<UserRole>(
                  segments: [
                    const ButtonSegment(value: UserRole.mahasiswa, label: Text('Mhs')),
                    const ButtonSegment(value: UserRole.dosen, label: Text('Dosen')),
                    if (currentAdmin.isAdminUniversitas)
                      const ButtonSegment(value: UserRole.admin, label: Text('Admin')),
                  ],
                  selected: {selectedRole},
                  onSelectionChanged: (val) {
                    setDialogState(() {
                      selectedRole = val.first;
                    });
                  },
                ),
                if (selectedRole == UserRole.admin && currentAdmin.isAdminUniversitas) ...[
                  const SizedBox(height: 12),
                  const Text('Tingkat Admin:', style: TextStyle(fontSize: 12, color: AppColors.textSecondary)),
                  const SizedBox(height: 4),
                  DropdownButtonFormField<AdminScope>(
                    initialValue: selectedAdminScope,
                    items: const [
                      DropdownMenuItem(value: AdminScope.fakultas, child: Text('Admin Fakultas')),
                      DropdownMenuItem(value: AdminScope.prodi, child: Text('Admin Program Studi')),
                    ],
                    onChanged: (val) {
                      if (val != null) setDialogState(() => selectedAdminScope = val);
                    },
                  ),
                ],
                const SizedBox(height: 12),
                Text(
                  selectedRole == UserRole.mahasiswa
                      ? 'NPM Mahasiswa:'
                      : (selectedRole == UserRole.dosen ? 'NIDN/NIP Dosen:' : 'Username Admin:'),
                  style: const TextStyle(fontSize: 12, color: AppColors.textSecondary),
                ),
                const SizedBox(height: 6),
                TextField(
                  controller: idController,
                  decoration: InputDecoration(
                    hintText: selectedRole == UserRole.mahasiswa
                        ? '210602004'
                        : (selectedRole == UserRole.dosen ? '0115088202' : 'admin_prodi_si'),
                  ),
                ),
                const SizedBox(height: 12),
                const Text('Nama Lengkap & Gelar:', style: TextStyle(fontSize: 12, color: AppColors.textSecondary)),
                const SizedBox(height: 6),
                TextField(
                  controller: nameController,
                  decoration: const InputDecoration(hintText: 'Nama lengkap'),
                ),
                const SizedBox(height: 12),
                const Text('Program Studi:', style: TextStyle(fontSize: 12, color: AppColors.textSecondary)),
                const SizedBox(height: 6),
                DropdownButtonFormField<String>(
                  initialValue: prodiOptions.contains(selectedProdi) ? selectedProdi : prodiOptions.first,
                  items: prodiOptions.map((p) {
                    String label = p;
                    if (p == 'Informatika') label = 'Informatika (FIK)';
                    if (p == 'Sistem Informasi') label = 'Sistem Informasi (FIK)';
                    if (p == 'Pendidikan Matematika') label = 'Pendidikan Matematika (FKIP)';
                    if (p.contains('BAA')) label = 'Biro Administrasi Akademik (BAA)';
                    return DropdownMenuItem(
                      value: p,
                      child: Text(label, style: const TextStyle(fontSize: 13)),
                    );
                  }).toList(),
                  onChanged: (val) {
                    if (val != null) {
                      setDialogState(() {
                        selectedProdi = val;
                        if (val == 'Biro Administrasi Akademik (BAA)') {
                          selectedFakultas = 'Universitas Almuslim';
                        } else if (val.contains('FKIP') || val.contains('Matematika')) {
                          selectedFakultas = 'FKIP';
                        } else {
                          selectedFakultas = 'Fakultas Ilmu Komputer';
                        }
                      });
                    }
                  },
                ),
              ],
            ),
          ),
          actions: [
            TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Batal')),
            ElevatedButton(
              style: ElevatedButton.styleFrom(
                backgroundColor: AppColors.primary,
                foregroundColor: Colors.white,
                elevation: 0,
              ),
              onPressed: () {
                if (idController.text.trim().isEmpty || nameController.text.trim().isEmpty) {
                  ScaffoldMessenger.of(context).showSnackBar(
                    const SnackBar(content: Text('Nomor induk dan nama wajib diisi'), backgroundColor: AppColors.error),
                  );
                  return;
                }

                repo.createUser(
                  identifier: idController.text.trim(),
                  name: nameController.text.trim(),
                  role: selectedRole,
                  email: emailController.text.trim().isNotEmpty
                      ? emailController.text.trim()
                      : '${idController.text.trim()}@almuslim.ac.id',
                  prodi: selectedProdi,
                  fakultas: selectedFakultas,
                  adminScope: selectedRole == UserRole.admin ? selectedAdminScope : null,
                );

                Navigator.pop(ctx);
                setState(() {});
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(
                    content: Text('Akun ${nameController.text.trim()} berhasil dibuat!'),
                    backgroundColor: AppColors.primary,
                  ),
                );
              },
              child: const Text('Simpan Akun'),
            ),
          ],
        ),
      ),
    );
  }

  // ----------------------------------------------------
  // TAB 2: MATA KULIAH, DOSEN PENGAMPU & KRS (MODERN FLAT)
  // ----------------------------------------------------
  Widget _buildCourseManagementTab(
    BuildContext context,
    UserModel currentAdmin,
    List<CourseClassModel> classes,
    AttendanceRepository repo,
  ) {
    final allStudents = repo.getAllStudents();
    final allLecturers = repo.getAllLecturers();
    final isProdi = currentAdmin.isAdminProdi;
    final isFak = currentAdmin.isAdminFakultas;
    final isUniv = currentAdmin.isAdminUniversitas;

    final themeColor = isUniv
        ? const Color(0xFF0F6B5C)
        : (isFak ? const Color(0xFF7C3AED) : const Color(0xFF0284C7));
    final themeBg = isUniv
        ? const Color(0xFFE6F4EA)
        : (isFak ? const Color(0xFFF3E8FF) : const Color(0xFFE0F2FE));

    // Filter Logic
    final query = _courseSearchController.text.trim().toLowerCase();
    final filteredMatkul = classes.where((c) {
      if (_selectedDayFilter != 'Semua' &&
          !c.scheduleDay.toLowerCase().contains(_selectedDayFilter.toLowerCase())) {
        return false;
      }
      if (query.isNotEmpty) {
        final matchName = c.courseName.toLowerCase().contains(query);
        final matchCode = c.courseCode.toLowerCase().contains(query);
        final matchLecturer = c.lecturerName.toLowerCase().contains(query);
        final matchRoom = c.roomName.toLowerCase().contains(query);
        final matchClass = c.className.toLowerCase().contains(query);
        if (!matchName && !matchCode && !matchLecturer && !matchRoom && !matchClass) {
          return false;
        }
      }
      return true;
    }).toList();

    // Summary Metrics
    final totalSks = classes.fold<int>(0, (sum, c) => sum + c.sks);
    final totalEnrolled = classes.fold<int>(0, (sum, c) => sum + c.enrolledStudentIds.length);

    final days = const ['Semua', 'Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat', 'Sabtu'];

    return Scaffold(
      backgroundColor: Colors.transparent,
      floatingActionButton: FloatingActionButton.extended(
        backgroundColor: themeColor,
        foregroundColor: Colors.white,
        elevation: 0,
        icon: const Icon(Icons.add_circle_outline_rounded, size: 18),
        label: Text(
          isProdi ? 'Tambah Mata Kuliah' : 'Tambah Kelas Baru',
          style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w600),
        ),
        onPressed: () => _showAddCourseDialog(context, currentAdmin, repo, allLecturers),
      ),
      body: ListView(
        padding: const EdgeInsets.all(AppDimensions.spaceMD),
        children: [
          // 1. Matkul Overview Header Bar
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
              border: Border.all(color: AppColors.border),
            ),
            child: Row(
              children: [
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'Total Kelas Aktif',
                        style: TextStyle(fontSize: 11, color: AppColors.textSecondary, fontWeight: FontWeight.w500),
                      ),
                      const SizedBox(height: 2),
                      Text(
                        '${classes.length} Kelas',
                        style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: themeColor),
                      ),
                    ],
                  ),
                ),
                Container(height: 30, width: 1, color: AppColors.border),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'Beban Kurikulum',
                        style: TextStyle(fontSize: 11, color: AppColors.textSecondary, fontWeight: FontWeight.w500),
                      ),
                      const SizedBox(height: 2),
                      Text(
                        '$totalSks SKS',
                        style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: Color(0xFF0F172A)),
                      ),
                    ],
                  ),
                ),
                Container(height: 30, width: 1, color: AppColors.border),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'Peserta KRS',
                        style: TextStyle(fontSize: 11, color: AppColors.textSecondary, fontWeight: FontWeight.w500),
                      ),
                      const SizedBox(height: 2),
                      Text(
                        '$totalEnrolled Mahasiswa',
                        style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: Color(0xFF15803D)),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 12),

          // 2. Search Box & Filter Hari
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
              border: Border.all(color: AppColors.border),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                // Search Input
                Container(
                  height: 42,
                  decoration: BoxDecoration(
                    color: const Color(0xFFF8FAFC),
                    borderRadius: BorderRadius.circular(8),
                    border: Border.all(color: const Color(0xFFCBD5E1)),
                  ),
                  child: TextField(
                    controller: _courseSearchController,
                    onChanged: (_) => setState(() {}),
                    style: const TextStyle(fontSize: 13),
                    decoration: InputDecoration(
                      hintText: 'Cari mata kuliah, kode, dosen, atau ruang...',
                      hintStyle: const TextStyle(fontSize: 12, color: AppColors.textMuted),
                      prefixIcon: const Icon(Icons.search_rounded, size: 20, color: AppColors.textSecondary),
                      suffixIcon: _courseSearchController.text.isNotEmpty
                          ? IconButton(
                              icon: const Icon(Icons.clear_rounded, size: 16),
                              onPressed: () {
                                _courseSearchController.clear();
                                setState(() {});
                              },
                            )
                          : null,
                      border: InputBorder.none,
                      contentPadding: const EdgeInsets.symmetric(vertical: 10),
                    ),
                  ),
                ),
                const SizedBox(height: 10),

                // Horizontal Day Filter Chips
                SingleChildScrollView(
                  scrollDirection: Axis.horizontal,
                  child: Row(
                    children: days.map((day) {
                      final isSelected = _selectedDayFilter == day;
                      return Padding(
                        padding: const EdgeInsets.only(right: 6),
                        child: InkWell(
                          onTap: () {
                            setState(() {
                              _selectedDayFilter = day;
                            });
                          },
                          borderRadius: BorderRadius.circular(20),
                          child: Container(
                            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                            decoration: BoxDecoration(
                              color: isSelected ? themeColor : const Color(0xFFF1F5F9),
                              borderRadius: BorderRadius.circular(20),
                              border: Border.all(
                                color: isSelected ? themeColor : const Color(0xFFE2E8F0),
                              ),
                            ),
                            child: Text(
                              day,
                              style: TextStyle(
                                fontSize: 11,
                                fontWeight: isSelected ? FontWeight.w700 : FontWeight.w500,
                                color: isSelected ? Colors.white : const Color(0xFF475569),
                              ),
                            ),
                          ),
                        ),
                      );
                    }).toList(),
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 14),

          // 3. Matkul Cards List
          if (filteredMatkul.isEmpty) ...[
            Container(
              padding: const EdgeInsets.symmetric(vertical: 40, horizontal: 20),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
                border: Border.all(color: AppColors.border),
              ),
              child: Center(
                child: Column(
                  children: [
                    const Icon(Icons.search_off_rounded, size: 48, color: AppColors.textMuted),
                    const SizedBox(height: 12),
                    const Text(
                      'Tidak ada mata kuliah yang cocok',
                      style: TextStyle(fontWeight: FontWeight.w700, fontSize: 14, color: AppColors.textPrimary),
                    ),
                    const SizedBox(height: 4),
                    const Text(
                      'Coba sesuaikan kata kunci pencarian atau filter hari jadwal.',
                      style: TextStyle(fontSize: 12, color: AppColors.textSecondary),
                      textAlign: TextAlign.center,
                    ),
                    const SizedBox(height: 14),
                    OutlinedButton(
                      style: OutlinedButton.styleFrom(
                        foregroundColor: themeColor,
                        side: BorderSide(color: themeColor),
                      ),
                      onPressed: () {
                        setState(() {
                          _courseSearchController.clear();
                          _selectedDayFilter = 'Semua';
                        });
                      },
                      child: const Text('Reset Filter', style: TextStyle(fontSize: 12)),
                    ),
                  ],
                ),
              ),
            ),
          ] else ...[
            ...filteredMatkul.map((cls) {
              final enrolledCount = cls.enrolledStudentIds.length;
              final isAssigned = cls.lecturerName.trim().isNotEmpty && cls.lecturerName != '-';

              return Container(
                margin: const EdgeInsets.only(bottom: 12),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(14),
                  border: Border.all(color: AppColors.border),
                  boxShadow: [
                    BoxShadow(
                      color: Colors.black.withValues(alpha: 0.02),
                      blurRadius: 6,
                      offset: const Offset(0, 2),
                    ),
                  ],
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    // Top Bar: Kode Matkul, SKS, Kelas, Peserta KRS
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
                      decoration: BoxDecoration(
                        color: const Color(0xFFF8FAFC),
                        borderRadius: const BorderRadius.vertical(top: Radius.circular(14)),
                        border: const Border(bottom: BorderSide(color: Color(0xFFF1F5F9))),
                      ),
                      child: Row(
                        children: [
                          // Kode Matkul
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 3),
                            decoration: BoxDecoration(
                              color: themeBg,
                              borderRadius: BorderRadius.circular(6),
                            ),
                            child: Text(
                              cls.courseCode,
                              style: TextStyle(
                                fontWeight: FontWeight.w800,
                                color: themeColor,
                                fontSize: 11,
                                fontFamily: 'monospace',
                              ),
                            ),
                          ),
                          const SizedBox(width: 5),

                          // SKS Badge
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 3),
                            decoration: BoxDecoration(
                              color: const Color(0xFFF1F5F9),
                              borderRadius: BorderRadius.circular(6),
                            ),
                            child: Text(
                              '${cls.sks} SKS',
                              style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 10, color: Color(0xFF475569)),
                            ),
                          ),
                          const SizedBox(width: 5),

                          // Kelas Badge
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 3),
                            decoration: BoxDecoration(
                              color: const Color(0xFF0F172A),
                              borderRadius: BorderRadius.circular(6),
                            ),
                            child: Text(
                              cls.className,
                              style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 10, color: Colors.white),
                            ),
                          ),
                          const SizedBox(width: 6),

                          // Peserta KRS Badge (Expanded right-aligned to prevent any overflow)
                          Expanded(
                            child: Align(
                              alignment: Alignment.centerRight,
                              child: Container(
                                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                                decoration: BoxDecoration(
                                  color: enrolledCount > 0 ? const Color(0xFFDCFCE7) : const Color(0xFFF1F5F9),
                                  borderRadius: BorderRadius.circular(12),
                                ),
                                child: Row(
                                  mainAxisSize: MainAxisSize.min,
                                  children: [
                                    Icon(
                                      Icons.people_alt_rounded,
                                      size: 13,
                                      color: enrolledCount > 0 ? const Color(0xFF15803D) : const Color(0xFF64748B),
                                    ),
                                    const SizedBox(width: 4),
                                    Flexible(
                                      child: Text(
                                        '$enrolledCount Peserta KRS',
                                        style: TextStyle(
                                          fontSize: 10.5,
                                          fontWeight: FontWeight.w700,
                                          color: enrolledCount > 0 ? const Color(0xFF15803D) : const Color(0xFF64748B),
                                        ),
                                        overflow: TextOverflow.ellipsis,
                                      ),
                                    ),
                                  ],
                                ),
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),

                    // Body: Nama Matkul & Detail Info
                    Padding(
                      padding: const EdgeInsets.all(14),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          // Nama Matkul
                          Text(
                            cls.courseName,
                            style: const TextStyle(
                              fontWeight: FontWeight.w800,
                              fontSize: 15.5,
                              color: Color(0xFF0F172A),
                              height: 1.25,
                            ),
                          ),
                          const SizedBox(height: 2),
                          Text(
                            'Program Studi ${cls.prodi} • ${cls.fakultas}',
                            style: const TextStyle(fontSize: 11.5, color: AppColors.textSecondary),
                          ),
                          const SizedBox(height: 12),

                          // Info Grid 2 Rows
                          Container(
                            padding: const EdgeInsets.all(10),
                            decoration: BoxDecoration(
                              color: const Color(0xFFF8FAFC),
                              borderRadius: BorderRadius.circular(8),
                              border: Border.all(color: const Color(0xFFF1F5F9)),
                            ),
                            child: Column(
                              children: [
                                // Row 1: Dosen Pengampu
                                Row(
                                  children: [
                                    Container(
                                      padding: const EdgeInsets.all(5),
                                      decoration: BoxDecoration(
                                        color: isAssigned ? themeBg : const Color(0xFFFEE2E2),
                                        shape: BoxShape.circle,
                                      ),
                                      child: Icon(
                                        Icons.person_rounded,
                                        size: 14,
                                        color: isAssigned ? themeColor : const Color(0xFFDC2626),
                                      ),
                                    ),
                                    const SizedBox(width: 8),
                                    const Text(
                                      'Dosen:',
                                      style: TextStyle(fontSize: 11.5, color: AppColors.textSecondary, fontWeight: FontWeight.w500),
                                    ),
                                    const SizedBox(width: 4),
                                    Expanded(
                                      child: Text(
                                        isAssigned ? cls.lecturerName : 'Belum Ditugaskan',
                                        style: TextStyle(
                                          fontSize: 12,
                                          fontWeight: FontWeight.w700,
                                          color: isAssigned ? const Color(0xFF0F172A) : const Color(0xFFDC2626),
                                        ),
                                        overflow: TextOverflow.ellipsis,
                                      ),
                                    ),
                                    if (isAssigned) ...[
                                      const Icon(Icons.check_circle_rounded, size: 14, color: Color(0xFF16A34A)),
                                    ],
                                  ],
                                ),
                                const Divider(height: 12, color: Color(0xFFE2E8F0)),

                                // Row 2: Jadwal Perkuliahan
                                Row(
                                  children: [
                                    const Icon(Icons.access_time_filled_rounded, size: 14, color: Color(0xFF64748B)),
                                    const SizedBox(width: 6),
                                    Expanded(
                                      child: Text(
                                        '${cls.scheduleDay}, ${cls.scheduleTime.replaceAll('WIB', '').trim()} WIB',
                                        style: const TextStyle(fontSize: 11.5, color: Color(0xFF334155), fontWeight: FontWeight.w600),
                                        overflow: TextOverflow.ellipsis,
                                      ),
                                    ),
                                  ],
                                ),
                                const SizedBox(height: 6),

                                // Row 3: Ruang Kuliah & Radius
                                Row(
                                  children: [
                                    const Icon(Icons.meeting_room_rounded, size: 14, color: Color(0xFF64748B)),
                                    const SizedBox(width: 6),
                                    Expanded(
                                      child: Text(
                                        '${cls.roomName} • Radius ${cls.roomRadiusMeters.toInt()}m',
                                        style: const TextStyle(fontSize: 11.5, color: Color(0xFF334155), fontWeight: FontWeight.w600),
                                        overflow: TextOverflow.ellipsis,
                                      ),
                                    ),
                                  ],
                                ),
                              ],
                            ),
                          ),
                          const SizedBox(height: 12),

                          // Action Buttons
                          Row(
                            children: [
                              Expanded(
                                flex: 1,
                                child: OutlinedButton.icon(
                                  style: OutlinedButton.styleFrom(
                                    foregroundColor: themeColor,
                                    side: BorderSide(color: themeColor, width: 1.2),
                                    padding: const EdgeInsets.symmetric(vertical: 8),
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
                                  ),
                                  icon: const Icon(Icons.person_pin_rounded, size: 16),
                                  label: const Text(
                                    'Tugaskan Dosen',
                                    style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700),
                                    overflow: TextOverflow.ellipsis,
                                    maxLines: 1,
                                  ),
                                  onPressed: () {
                                    _showAssignLecturerDialog(context, cls, repo, allLecturers);
                                  },
                                ),
                              ),
                              const SizedBox(width: 8),
                              Expanded(
                                flex: 1,
                                child: ElevatedButton.icon(
                                  style: ElevatedButton.styleFrom(
                                    backgroundColor: themeColor,
                                    foregroundColor: Colors.white,
                                    elevation: 0,
                                    padding: const EdgeInsets.symmetric(vertical: 8),
                                    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
                                  ),
                                  icon: const Icon(Icons.how_to_reg_rounded, size: 16),
                                  label: Text(
                                    'Kelola KRS ($enrolledCount)',
                                    style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w700),
                                    overflow: TextOverflow.ellipsis,
                                    maxLines: 1,
                                  ),
                                  onPressed: () {
                                    _showManageKrsDialog(context, cls, repo, allStudents);
                                  },
                                ),
                              ),
                            ],
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
              );
            }),
          ],
          const SizedBox(height: 100),
        ],
      ),
    );
  }

  void _showAssignLecturerDialog(
    BuildContext context,
    CourseClassModel cls,
    AttendanceRepository repo,
    List<UserModel> lecturers,
  ) {
    if (lecturers.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Tidak ada dosen tersedia')),
      );
      return;
    }
    final lecturerIds = lecturers.map((d) => d.id).toList();
    String selectedLecturerId = lecturerIds.contains(cls.lecturerId)
        ? cls.lecturerId
        : lecturerIds.first;

    showDialog(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (context, setDialogState) => AlertDialog(
          title: Text('Tugaskan Dosen: ${cls.courseName}', style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w700)),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text('Pilih Dosen Pengampu Resmi:', style: TextStyle(fontSize: 12, color: AppColors.textSecondary)),
              const SizedBox(height: 8),
              DropdownButtonFormField<String>(
                initialValue: lecturerIds.contains(selectedLecturerId) ? selectedLecturerId : lecturerIds.first,
                decoration: const InputDecoration(contentPadding: EdgeInsets.symmetric(horizontal: 12)),
                items: lecturers
                    .map((d) => DropdownMenuItem(
                          value: d.id,
                          child: Text('${d.name} (${d.identifier})', style: const TextStyle(fontSize: 13)),
                        ))
                    .toList(),
                onChanged: (val) {
                  if (val != null) setDialogState(() => selectedLecturerId = val);
                },
              ),
            ],
          ),
          actions: [
            TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Batal')),
            ElevatedButton(
              style: ElevatedButton.styleFrom(backgroundColor: AppColors.primary, foregroundColor: Colors.white),
              onPressed: () {
                repo.assignLecturerToClass(cls.id, selectedLecturerId);
                Navigator.pop(ctx);
                setState(() {});
                ScaffoldMessenger.of(context).showSnackBar(
                  const SnackBar(content: Text('Dosen pengampu berhasil diperbarui'), backgroundColor: AppColors.primary),
                );
              },
              child: const Text('Simpan'),
            ),
          ],
        ),
      ),
    );
  }

  void _showManageKrsDialog(
    BuildContext context,
    CourseClassModel cls,
    AttendanceRepository repo,
    List<UserModel> allStudents,
  ) {
    List<String> tempEnrolled = List.from(cls.enrolledStudentIds);
    // Prioritaskan mahasiswa di prodi yang sama
    final relevantStudents = allStudents.where((s) => s.prodi == cls.prodi).toList();

    showDialog(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (context, setDialogState) => AlertDialog(
          title: Text('Plotting KRS: ${cls.courseName}', style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w700)),
          content: SizedBox(
            width: double.maxFinite,
            child: ListView.builder(
              shrinkWrap: true,
              itemCount: relevantStudents.length,
              itemBuilder: (context, i) {
                final student = relevantStudents[i];
                final isSelected = tempEnrolled.contains(student.id);

                return CheckboxListTile(
                  title: Text(student.name, style: const TextStyle(fontWeight: FontWeight.w600, fontSize: 13)),
                  subtitle: Text('NPM: ${student.identifier} • ${student.prodi}', style: const TextStyle(fontSize: 11)),
                  value: isSelected,
                  activeColor: AppColors.primary,
                  onChanged: (checked) {
                    setDialogState(() {
                      if (checked == true) {
                        tempEnrolled.add(student.id);
                      } else {
                        tempEnrolled.remove(student.id);
                      }
                    });
                  },
                );
              },
            ),
          ),
          actions: [
            TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Batal')),
            ElevatedButton(
              style: ElevatedButton.styleFrom(backgroundColor: AppColors.primary, foregroundColor: Colors.white),
              onPressed: () {
                repo.updateClassKrs(cls.id, tempEnrolled);
                Navigator.pop(ctx);
                setState(() {});
                ScaffoldMessenger.of(context).showSnackBar(
                  SnackBar(
                    content: Text('KRS diperbarui: ${tempEnrolled.length} mahasiswa terdaftar'),
                    backgroundColor: AppColors.primary,
                  ),
                );
              },
              child: const Text('Simpan KRS'),
            ),
          ],
        ),
      ),
    );
  }

  void _showAddCourseDialog(
    BuildContext context,
    UserModel currentAdmin,
    AttendanceRepository repo,
    List<UserModel> lecturers,
  ) {
    if (lecturers.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Tidak ada dosen tersedia untuk ditugaskan')),
      );
      return;
    }
    final codeController = TextEditingController();
    final nameController = TextEditingController();
    final classController = TextEditingController(text: 'Kelas A');
    final roomController = TextEditingController(text: 'Lab Komputer 2');
    final lecturerIds = lecturers.map((d) => d.id).toList();
    String selectedLecturerId = lecturerIds.first;

    const courseProdiOptions = ['Informatika', 'Sistem Informasi', 'Pendidikan Matematika'];
    String selectedCourseProdi = courseProdiOptions.contains(currentAdmin.prodi)
        ? currentAdmin.prodi
        : 'Informatika';

    showDialog(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (context, setDialogState) => AlertDialog(
          title: const Text('Tambah Mata Kuliah Baru', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w700)),
          content: SingleChildScrollView(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                TextField(controller: codeController, decoration: const InputDecoration(labelText: 'Kode MK (mis. IF-305)')),
                const SizedBox(height: 8),
                TextField(controller: nameController, decoration: const InputDecoration(labelText: 'Nama Mata Kuliah')),
                const SizedBox(height: 8),
                TextField(controller: classController, decoration: const InputDecoration(labelText: 'Nama Kelas (mis. Kelas A)')),
                const SizedBox(height: 8),
                TextField(controller: roomController, decoration: const InputDecoration(labelText: 'Ruang Kuliah')),
                const SizedBox(height: 12),
                if (currentAdmin.isAdminUniversitas) ...[
                  const Text('Program Studi:', style: TextStyle(fontSize: 12, color: AppColors.textSecondary)),
                  const SizedBox(height: 4),
                  DropdownButtonFormField<String>(
                    initialValue: selectedCourseProdi,
                    items: courseProdiOptions
                        .map((p) => DropdownMenuItem(value: p, child: Text(p, style: const TextStyle(fontSize: 13))))
                        .toList(),
                    onChanged: (val) {
                      if (val != null) setDialogState(() => selectedCourseProdi = val);
                    },
                  ),
                  const SizedBox(height: 12),
                ],
                const Text('Dosen Pengampu:', style: TextStyle(fontSize: 12, color: AppColors.textSecondary)),
                DropdownButtonFormField<String>(
                  initialValue: lecturerIds.contains(selectedLecturerId) ? selectedLecturerId : lecturerIds.first,
                  items: lecturers
                      .map((d) => DropdownMenuItem(value: d.id, child: Text(d.name, style: const TextStyle(fontSize: 13))))
                      .toList(),
                  onChanged: (val) {
                    if (val != null) setDialogState(() => selectedLecturerId = val);
                  },
                ),
              ],
            ),
          ),
          actions: [
            TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Batal')),
            ElevatedButton(
              style: ElevatedButton.styleFrom(backgroundColor: AppColors.primary, foregroundColor: Colors.white),
              onPressed: () {
                if (codeController.text.trim().isEmpty || nameController.text.trim().isEmpty) return;

                final effectiveProdi = currentAdmin.isAdminUniversitas ? selectedCourseProdi : currentAdmin.prodi;
                final effectiveFak = effectiveProdi.contains('Matematika') ? 'FKIP' : 'Fakultas Ilmu Komputer';

                repo.createCourseClass(
                  courseCode: codeController.text.trim(),
                  courseName: nameController.text.trim(),
                  className: classController.text.trim(),
                  sks: 3,
                  lecturerId: selectedLecturerId,
                  roomName: roomController.text.trim(),
                  roomLatitude: 5.197820,
                  roomLongitude: 96.702950,
                  scheduleDay: 'Senin',
                  scheduleTime: '08:00 - 10:30 WIB',
                  prodi: effectiveProdi,
                  fakultas: effectiveFak,
                );

                Navigator.pop(ctx);
                setState(() {});
              },
              child: const Text('Tambah'),
            ),
          ],
        ),
      ),
    );
  }

  // ----------------------------------------------------
  // TAB 3: KALENDER AKADEMIK (DIKELOLA ADMIN UNIVERSITAS)
  // ----------------------------------------------------
  Widget _buildCalendarTab(
    BuildContext context,
    UserModel currentAdmin,
    List<AcademicEventModel> events,
    AttendanceRepository repo,
  ) {
    final dateFormat = DateFormat('dd MMM yyyy');
    final isUniv = currentAdmin.isAdminUniversitas;

    return Scaffold(
      backgroundColor: Colors.transparent,
      floatingActionButton: isUniv
          ? FloatingActionButton.extended(
              backgroundColor: AppColors.primary,
              foregroundColor: Colors.white,
              elevation: 0,
              icon: const Icon(Icons.event_note_rounded, size: 18),
              label: const Text('Tambah Agenda Master', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600)),
              onPressed: () => _showAddEventDialog(context, repo),
            )
          : null,
      body: ListView(
        padding: const EdgeInsets.all(AppDimensions.spaceMD),
        children: [
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: isUniv ? AppColors.infoBg : const Color(0xFFF0FDF4),
              borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
              border: Border.all(color: isUniv ? AppColors.info.withValues(alpha: 0.2) : AppColors.success.withValues(alpha: 0.2)),
            ),
            child: Row(
              children: [
                Icon(isUniv ? Icons.admin_panel_settings_rounded : Icons.verified_rounded,
                    color: isUniv ? AppColors.info : AppColors.success, size: 20),
                const SizedBox(width: 8),
                Expanded(
                  child: Text(
                    isUniv
                        ? 'Wewenang Admin Universitas: Anda berhak menambah dan mengubah agenda master kalender akademik.'
                        : 'Kalender Akademik Resmi Universitas Almuslim (Mode Pantau / Read-Only).',
                    style: TextStyle(
                      fontSize: 11,
                      color: isUniv ? AppColors.info : AppColors.success,
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: AppDimensions.spaceMD),
          ...events.map((event) {
            return Container(
              margin: const EdgeInsets.only(bottom: AppDimensions.spaceMD),
              padding: const EdgeInsets.all(AppDimensions.spaceMD),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
                border: Border.all(color: AppColors.border),
              ),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Container(
                    width: 44,
                    height: 44,
                    decoration: BoxDecoration(
                      color: AppColors.primary.withValues(alpha: 0.08),
                      borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
                    ),
                    child: const Icon(Icons.calendar_month_rounded, color: AppColors.primary, size: 22),
                  ),
                  const SizedBox(width: AppDimensions.spaceMD),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          event.title,
                          style: const TextStyle(fontWeight: FontWeight.w700, fontSize: 14),
                        ),
                        const SizedBox(height: 2),
                        Text(
                          '${dateFormat.format(event.startDate)} - ${dateFormat.format(event.endDate)}',
                          style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: AppColors.primary),
                        ),
                        const SizedBox(height: 4),
                        Text(
                          event.description,
                          style: const TextStyle(fontSize: 12, color: AppColors.textSecondary),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            );
          }),
        ],
      ),
    );
  }

  void _showAddEventDialog(BuildContext context, AttendanceRepository repo) {
    final titleController = TextEditingController();
    final descController = TextEditingController();

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Tambah Agenda Kalender Akademik Master'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            TextField(controller: titleController, decoration: const InputDecoration(labelText: 'Nama Agenda')),
            const SizedBox(height: 8),
            TextField(controller: descController, decoration: const InputDecoration(labelText: 'Keterangan Agenda')),
          ],
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Batal')),
          ElevatedButton(
            style: ElevatedButton.styleFrom(backgroundColor: AppColors.primary, foregroundColor: Colors.white),
            onPressed: () {
              if (titleController.text.trim().isEmpty) return;
              repo.addAcademicEvent(
                AcademicEventModel(
                  id: 'evt_${DateTime.now().millisecondsSinceEpoch}',
                  title: titleController.text.trim(),
                  description: descController.text.trim(),
                  startDate: DateTime.now(),
                  endDate: DateTime.now().add(const Duration(days: 14)),
                  category: 'kuliah',
                ),
              );
              Navigator.pop(ctx);
              setState(() {});
            },
            child: const Text('Simpan'),
          ),
        ],
      ),
    );
  }

  // ----------------------------------------------------
  // TAB 4: LOKASI RUANG & RADIUS (DIKELOLA ADMIN FAKULTAS & UNIVERSITAS)
  // ----------------------------------------------------
  Widget _buildRoomLocationTab(
    BuildContext context,
    UserModel currentAdmin,
    List<CourseClassModel> classes,
    AttendanceRepository repo,
  ) {
    final isUniv = currentAdmin.isAdminUniversitas;
    final isFak = currentAdmin.isAdminFakultas;
    final themeColor = isUniv
        ? const Color(0xFF0F6B5C)
        : (isFak ? const Color(0xFF7C3AED) : const Color(0xFF0284C7));
    final themeBg = isUniv
        ? const Color(0xFFE6F4EA)
        : (isFak ? const Color(0xFFF3E8FF) : const Color(0xFFE0F2FE));

    // Filter Logic
    final query = _roomSearchController.text.trim().toLowerCase();
    final filteredRooms = classes.where((c) {
      if (_selectedRoomTypeFilter == 'Lab Komputer' && !c.roomName.toLowerCase().contains('lab')) {
        return false;
      }
      if (_selectedRoomTypeFilter == 'Ruang Kuliah' && c.roomName.toLowerCase().contains('lab')) {
        return false;
      }
      if (query.isNotEmpty) {
        final matchRoom = c.roomName.toLowerCase().contains(query);
        final matchCourse = c.courseName.toLowerCase().contains(query);
        final matchCode = c.courseCode.toLowerCase().contains(query);
        final matchProdi = c.prodi.toLowerCase().contains(query);
        final matchFakultas = c.fakultas.toLowerCase().contains(query);
        if (!matchRoom && !matchCourse && !matchCode && !matchProdi && !matchFakultas) {
          return false;
        }
      }
      return true;
    }).toList();

    final labCount = classes.where((c) => c.roomName.toLowerCase().contains('lab')).length;
    final classRoomCount = classes.length - labCount;

    return ListView(
      padding: const EdgeInsets.fromLTRB(AppDimensions.spaceMD, AppDimensions.spaceMD, AppDimensions.spaceMD, 100),
      children: [
        // 1. Top Geofence Status KPI Bar
        Container(
          margin: const EdgeInsets.only(bottom: 12),
          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(12),
            border: Border.all(color: const Color(0xFFE2E8F0)),
            boxShadow: const [
              BoxShadow(
                color: Color(0x06000000),
                blurRadius: 6,
                offset: Offset(0, 2),
              ),
            ],
          ),
          child: Row(
            children: [
              Container(
                padding: const EdgeInsets.all(8),
                decoration: BoxDecoration(
                  color: themeBg,
                  shape: BoxShape.circle,
                ),
                child: Icon(Icons.share_location_rounded, size: 20, color: themeColor),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Master Lokasi & Geofence Ruang',
                      style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: themeColor),
                    ),
                    const SizedBox(height: 2),
                    Text(
                      '${classes.length} Titik Ruang • Radius Standar 30m Aktif',
                      style: const TextStyle(fontSize: 11, color: Color(0xFF64748B), fontWeight: FontWeight.w500),
                    ),
                  ],
                ),
              ),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                decoration: BoxDecoration(
                  color: const Color(0xFFDCFCE7),
                  borderRadius: BorderRadius.circular(6),
                ),
                child: const Text(
                  'GPS AKTIF',
                  style: TextStyle(fontSize: 9.5, fontWeight: FontWeight.w800, color: Color(0xFF15803D)),
                ),
              ),
            ],
          ),
        ),

        // 2. Search Bar & Filter Kategori Ruang
        Container(
          margin: const EdgeInsets.only(bottom: 12),
          padding: const EdgeInsets.all(12),
          decoration: BoxDecoration(
            color: Colors.white,
            borderRadius: BorderRadius.circular(12),
            border: Border.all(color: const Color(0xFFE2E8F0)),
          ),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              // Search Input Field
              Container(
                height: 42,
                decoration: BoxDecoration(
                  color: const Color(0xFFF8FAFC),
                  borderRadius: BorderRadius.circular(8),
                  border: Border.all(color: const Color(0xFFCBD5E1)),
                ),
                child: TextField(
                  controller: _roomSearchController,
                  onChanged: (_) => setState(() {}),
                  style: const TextStyle(fontSize: 13),
                  decoration: InputDecoration(
                    hintText: 'Cari ruang, gedung, atau mata kuliah...',
                    hintStyle: const TextStyle(fontSize: 12, color: AppColors.textMuted),
                    prefixIcon: const Icon(Icons.search_rounded, size: 18, color: AppColors.textSecondary),
                    suffixIcon: _roomSearchController.text.isNotEmpty
                        ? IconButton(
                            icon: const Icon(Icons.clear_rounded, size: 16),
                            onPressed: () {
                              setState(() {
                                _roomSearchController.clear();
                              });
                            },
                          )
                        : null,
                    border: InputBorder.none,
                    contentPadding: const EdgeInsets.symmetric(vertical: 10),
                  ),
                ),
              ),
              const SizedBox(height: 10),

              // Filter Chips
              SingleChildScrollView(
                scrollDirection: Axis.horizontal,
                child: Row(
                  children: [
                    _buildRoomFilterChip('Semua', 'Semua (${classes.length})', themeColor),
                    const SizedBox(width: 6),
                    _buildRoomFilterChip('Lab Komputer', 'Lab Komputer ($labCount)', themeColor),
                    const SizedBox(width: 6),
                    _buildRoomFilterChip('Ruang Kuliah', 'Ruang Kuliah ($classRoomCount)', themeColor),
                  ],
                ),
              ),
            ],
          ),
        ),

        // 3. List of Room / Class Cards
        if (filteredRooms.isEmpty)
          Container(
            padding: const EdgeInsets.all(32),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(12),
              border: Border.all(color: const Color(0xFFE2E8F0)),
            ),
            child: Center(
              child: Column(
                children: [
                  const Icon(Icons.meeting_room_outlined, size: 48, color: AppColors.textMuted),
                  const SizedBox(height: 12),
                  const Text(
                    'Tidak ada ruang kelas yang sesuai',
                    style: TextStyle(fontWeight: FontWeight.w700, fontSize: 14),
                  ),
                  const SizedBox(height: 4),
                  const Text(
                    'Coba sesuaikan kata kunci pencarian atau ganti filter ruang.',
                    style: TextStyle(fontSize: 12, color: AppColors.textSecondary),
                    textAlign: TextAlign.center,
                  ),
                  const SizedBox(height: 12),
                  OutlinedButton(
                    onPressed: () {
                      setState(() {
                        _roomSearchController.clear();
                        _selectedRoomTypeFilter = 'Semua';
                      });
                    },
                    child: const Text('Reset Pencarian', style: TextStyle(fontSize: 12)),
                  ),
                ],
              ),
            ),
          )
        else
          ...filteredRooms.map((cls) {
            final isLab = cls.roomName.toLowerCase().contains('lab');

            return Container(
              margin: const EdgeInsets.only(bottom: 12),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(14),
                border: Border.all(color: const Color(0xFFE2E8F0)),
                boxShadow: const [
                  BoxShadow(
                    color: Color(0x06000000),
                    blurRadius: 8,
                    offset: Offset(0, 2),
                  ),
                ],
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  // Card Header: Badges Row (Anti-Overflow with Flexible)
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
                    decoration: const BoxDecoration(
                      color: Color(0xFFF8FAFC),
                      borderRadius: BorderRadius.vertical(top: Radius.circular(14)),
                      border: Border(bottom: BorderSide(color: Color(0xFFF1F5F9))),
                    ),
                    child: Row(
                      children: [
                        // Room Category Pill
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 3),
                          decoration: BoxDecoration(
                            color: isLab ? const Color(0xFFEDE9FE) : const Color(0xFFE0F2FE),
                            borderRadius: BorderRadius.circular(6),
                          ),
                          child: Row(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              Icon(
                                isLab ? Icons.computer_rounded : Icons.meeting_room_rounded,
                                size: 12,
                                color: isLab ? const Color(0xFF7C3AED) : const Color(0xFF0284C7),
                              ),
                              const SizedBox(width: 4),
                              Text(
                                isLab ? 'LABORATORIUM' : 'RUANG KULIAH',
                                style: TextStyle(
                                  fontWeight: FontWeight.w800,
                                  color: isLab ? const Color(0xFF7C3AED) : const Color(0xFF0284C7),
                                  fontSize: 10,
                                ),
                              ),
                            ],
                          ),
                        ),
                        const SizedBox(width: 6),
                        // Class Pill
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 3),
                          decoration: BoxDecoration(
                            color: const Color(0xFF0F172A),
                            borderRadius: BorderRadius.circular(6),
                          ),
                          child: Text(
                            cls.className,
                            style: const TextStyle(
                              fontWeight: FontWeight.w700,
                              color: Colors.white,
                              fontSize: 10.5,
                            ),
                          ),
                        ),
                        const SizedBox(width: 6),
                        // Fakultas Badge (Expanded right-aligned, 100% immune to overflow)
                        Expanded(
                          child: Align(
                            alignment: Alignment.centerRight,
                            child: Container(
                              padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 3),
                              decoration: BoxDecoration(
                                color: Colors.white,
                                borderRadius: BorderRadius.circular(6),
                                border: Border.all(color: const Color(0xFFCBD5E1)),
                              ),
                              child: Text(
                                cls.fakultas,
                                style: const TextStyle(
                                  fontSize: 9.5,
                                  fontWeight: FontWeight.w600,
                                  color: Color(0xFF475569),
                                ),
                                overflow: TextOverflow.ellipsis,
                                maxLines: 1,
                              ),
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),

                  // Card Body
                  Padding(
                    padding: const EdgeInsets.all(14),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        // Course Name (Wraps naturally to multiple lines, zero overflow)
                        Text(
                          cls.courseName,
                          style: const TextStyle(
                            fontWeight: FontWeight.w800,
                            fontSize: 15,
                            color: Color(0xFF0F172A),
                            height: 1.25,
                          ),
                        ),
                        const SizedBox(height: 2),
                        Text(
                          'Kode: ${cls.courseCode} • Program Studi ${cls.prodi}',
                          style: const TextStyle(fontSize: 11, color: Color(0xFF64748B), fontWeight: FontWeight.w500),
                        ),
                        const SizedBox(height: 12),

                        // Ruang & Geofence Coordinates Container
                        Container(
                          padding: const EdgeInsets.all(12),
                          decoration: BoxDecoration(
                            color: const Color(0xFFF8FAFC),
                            borderRadius: BorderRadius.circular(10),
                            border: Border.all(color: const Color(0xFFE2E8F0)),
                          ),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              // Ruang Kuliah Row
                              Row(
                                children: [
                                  Container(
                                    padding: const EdgeInsets.all(6),
                                    decoration: BoxDecoration(
                                      color: themeBg,
                                      borderRadius: BorderRadius.circular(6),
                                    ),
                                    child: Icon(
                                      isLab ? Icons.computer_rounded : Icons.meeting_room_rounded,
                                      size: 16,
                                      color: themeColor,
                                    ),
                                  ),
                                  const SizedBox(width: 8),
                                  Expanded(
                                    child: Column(
                                      crossAxisAlignment: CrossAxisAlignment.start,
                                      children: [
                                        const Text(
                                          'Nama Ruang & Lokasi Gedung',
                                          style: TextStyle(fontSize: 10, color: Color(0xFF64748B), fontWeight: FontWeight.w500),
                                        ),
                                        Text(
                                          cls.roomName,
                                          style: const TextStyle(
                                            fontSize: 12.5,
                                            fontWeight: FontWeight.w700,
                                            color: Color(0xFF0F172A),
                                          ),
                                          overflow: TextOverflow.ellipsis,
                                        ),
                                      ],
                                    ),
                                  ),
                                ],
                              ),
                              const Divider(height: 16, color: Color(0xFFE2E8F0)),

                              // Latitude & Longitude Dual-Column Grid
                              Row(
                                children: [
                                  // Latitude Box
                                  Expanded(
                                    child: Container(
                                      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 7),
                                      decoration: BoxDecoration(
                                        color: Colors.white,
                                        borderRadius: BorderRadius.circular(8),
                                        border: Border.all(color: const Color(0xFFE2E8F0)),
                                      ),
                                      child: Column(
                                        crossAxisAlignment: CrossAxisAlignment.start,
                                        children: [
                                          const Row(
                                            children: [
                                              Icon(Icons.location_on_outlined, size: 12, color: Color(0xFF64748B)),
                                              SizedBox(width: 4),
                                              Text(
                                                'LATITUDE',
                                                style: TextStyle(fontSize: 9.5, fontWeight: FontWeight.w700, color: Color(0xFF64748B)),
                                              ),
                                            ],
                                          ),
                                          const SizedBox(height: 3),
                                          Text(
                                            cls.roomLatitude.toString(),
                                            style: const TextStyle(
                                              fontSize: 12,
                                              fontWeight: FontWeight.w700,
                                              fontFamily: 'monospace',
                                              color: Color(0xFF0F172A),
                                            ),
                                          ),
                                        ],
                                      ),
                                    ),
                                  ),
                                  const SizedBox(width: 8),
                                  // Longitude Box
                                  Expanded(
                                    child: Container(
                                      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 7),
                                      decoration: BoxDecoration(
                                        color: Colors.white,
                                        borderRadius: BorderRadius.circular(8),
                                        border: Border.all(color: const Color(0xFFE2E8F0)),
                                      ),
                                      child: Column(
                                        crossAxisAlignment: CrossAxisAlignment.start,
                                        children: [
                                          const Row(
                                            children: [
                                              Icon(Icons.explore_outlined, size: 12, color: Color(0xFF64748B)),
                                              SizedBox(width: 4),
                                              Text(
                                                'LONGITUDE',
                                                style: TextStyle(fontSize: 9.5, fontWeight: FontWeight.w700, color: Color(0xFF64748B)),
                                              ),
                                            ],
                                          ),
                                          const SizedBox(height: 3),
                                          Text(
                                            cls.roomLongitude.toString(),
                                            style: const TextStyle(
                                              fontSize: 12,
                                              fontWeight: FontWeight.w700,
                                              fontFamily: 'monospace',
                                              color: Color(0xFF0F172A),
                                            ),
                                          ),
                                        ],
                                      ),
                                    ),
                                  ),
                                ],
                              ),
                              const SizedBox(height: 8),

                              // Radius Geofence Strip
                              Container(
                                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 7),
                                decoration: BoxDecoration(
                                  color: const Color(0xFFECFDF5),
                                  borderRadius: BorderRadius.circular(8),
                                  border: Border.all(color: const Color(0xFFA7F3D0)),
                                ),
                                child: Row(
                                  children: [
                                    const Icon(Icons.radar_rounded, size: 15, color: Color(0xFF059669)),
                                    const SizedBox(width: 6),
                                    const Expanded(
                                      child: Text(
                                        'Radius Geofence Presensi',
                                        style: TextStyle(fontSize: 11, fontWeight: FontWeight.w600, color: Color(0xFF065F46)),
                                      ),
                                    ),
                                    Container(
                                      padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                                      decoration: BoxDecoration(
                                        color: const Color(0xFF059669),
                                        borderRadius: BorderRadius.circular(4),
                                      ),
                                      child: Text(
                                        '${cls.roomRadiusMeters.toInt()} Meter (Default)',
                                        style: const TextStyle(fontSize: 10, fontWeight: FontWeight.w800, color: Colors.white),
                                      ),
                                    ),
                                  ],
                                ),
                              ),
                            ],
                          ),
                        ),
                        const SizedBox(height: 10),

                        // Action Buttons: Salin Titik & Ubah Radius
                        Row(
                          children: [
                            Expanded(
                              flex: 1,
                              child: OutlinedButton.icon(
                                style: OutlinedButton.styleFrom(
                                  padding: const EdgeInsets.symmetric(vertical: 8),
                                  side: const BorderSide(color: Color(0xFFCBD5E1)),
                                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
                                ),
                                icon: const Icon(Icons.copy_rounded, size: 14, color: Color(0xFF475569)),
                                label: const Text(
                                  'Salin GPS',
                                  style: TextStyle(fontSize: 11.5, color: Color(0xFF334155), fontWeight: FontWeight.w600),
                                  overflow: TextOverflow.ellipsis,
                                  maxLines: 1,
                                ),
                                onPressed: () {
                                  Clipboard.setData(
                                    ClipboardData(text: '${cls.roomLatitude}, ${cls.roomLongitude}'),
                                  );
                                  ScaffoldMessenger.of(context).showSnackBar(
                                    SnackBar(
                                      content: Text('Koordinat ${cls.roomName} disalin ke clipboard!'),
                                      duration: const Duration(seconds: 2),
                                    ),
                                  );
                                },
                              ),
                            ),
                            const SizedBox(width: 8),
                            Expanded(
                              flex: 1,
                              child: ElevatedButton.icon(
                                style: ElevatedButton.styleFrom(
                                  backgroundColor: themeColor,
                                  foregroundColor: Colors.white,
                                  elevation: 0,
                                  padding: const EdgeInsets.symmetric(vertical: 8),
                                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(8)),
                                ),
                                icon: const Icon(Icons.edit_location_alt_rounded, size: 15),
                                label: const Text(
                                  'Ubah Radius',
                                  style: TextStyle(fontSize: 11.5, fontWeight: FontWeight.w700),
                                  overflow: TextOverflow.ellipsis,
                                  maxLines: 1,
                                ),
                                onPressed: () {
                                  _showEditRoomLocationDialog(context, cls, repo, themeColor);
                                },
                              ),
                            ),
                          ],
                        ),
                        const SizedBox(height: 8),

                        // Catatan Validasi Geofence
                        Container(
                          padding: const EdgeInsets.all(10),
                          decoration: BoxDecoration(
                            color: const Color(0xFFF0FDF4),
                            borderRadius: BorderRadius.circular(8),
                            border: Border.all(color: const Color(0xFFDCFCE7)),
                          ),
                          child: const Row(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Icon(Icons.verified_user_outlined, size: 15, color: Color(0xFF16A34A)),
                              SizedBox(width: 8),
                              Expanded(
                                child: Text(
                                  'Catatan Penelitian: Koordinat ruang ditetapkan admin pada data master kelas, bukan dari HP dosen.',
                                  style: TextStyle(fontSize: 10.5, color: Color(0xFF166534), height: 1.35),
                                ),
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            );
          }),
      ],
    );
  }

  Widget _buildRoomFilterChip(String filterKey, String label, Color themeColor) {
    final isSelected = _selectedRoomTypeFilter == filterKey;
    return InkWell(
      onTap: () {
        setState(() {
          _selectedRoomTypeFilter = filterKey;
        });
      },
      borderRadius: BorderRadius.circular(20),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
        decoration: BoxDecoration(
          color: isSelected ? themeColor : const Color(0xFFF1F5F9),
          borderRadius: BorderRadius.circular(20),
          border: Border.all(
            color: isSelected ? themeColor : const Color(0xFFE2E8F0),
          ),
        ),
        child: Text(
          label,
          style: TextStyle(
            fontSize: 11,
            fontWeight: isSelected ? FontWeight.w700 : FontWeight.w500,
            color: isSelected ? Colors.white : const Color(0xFF475569),
          ),
        ),
      ),
    );
  }

  void _showEditRoomLocationDialog(
    BuildContext context,
    CourseClassModel cls,
    AttendanceRepository repo,
    Color themeColor,
  ) {
    final roomNameController = TextEditingController(text: cls.roomName);
    final latController = TextEditingController(text: cls.roomLatitude.toString());
    final lonController = TextEditingController(text: cls.roomLongitude.toString());
    double selectedRadius = cls.roomRadiusMeters;

    showDialog(
      context: context,
      builder: (ctx) => StatefulBuilder(
        builder: (context, setDialogState) {
          return AlertDialog(
            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
            title: Row(
              children: [
                Container(
                  padding: const EdgeInsets.all(8),
                  decoration: BoxDecoration(
                    color: themeColor.withValues(alpha: 0.1),
                    borderRadius: BorderRadius.circular(8),
                  ),
                  child: Icon(Icons.edit_location_alt_rounded, color: themeColor, size: 22),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'Ubah Lokasi & Radius',
                        style: TextStyle(fontSize: 16, fontWeight: FontWeight.w700),
                      ),
                      Text(
                        '${cls.courseName} (${cls.className})',
                        style: const TextStyle(fontSize: 11, color: AppColors.textSecondary),
                        overflow: TextOverflow.ellipsis,
                      ),
                    ],
                  ),
                ),
              ],
            ),
            content: SingleChildScrollView(
              child: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text('Nama Ruang & Gedung:', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w600)),
                  const SizedBox(height: 6),
                  TextField(
                    controller: roomNameController,
                    style: const TextStyle(fontSize: 13),
                    decoration: InputDecoration(
                      hintText: 'Misal: Lab Komputer 2 (Gedung Timur)',
                      prefixIcon: const Icon(Icons.meeting_room_outlined, size: 18),
                      contentPadding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
                      border: OutlineInputBorder(borderRadius: BorderRadius.circular(8)),
                    ),
                  ),
                  const SizedBox(height: 14),

                  // Preset Gedung Kampus Cepat
                  const Text('Pilih Titik Kampus Cepat:', style: TextStyle(fontSize: 11, color: AppColors.textSecondary, fontWeight: FontWeight.w600)),
                  const SizedBox(height: 6),
                  Wrap(
                    spacing: 6,
                    runSpacing: 6,
                    children: [
                      ActionChip(
                        avatar: const Icon(Icons.place_rounded, size: 14),
                        label: const Text('Lab Komputer (Gedung Timur)', style: TextStyle(fontSize: 10.5)),
                        onPressed: () {
                          setDialogState(() {
                            latController.text = '5.197820';
                            lonController.text = '96.702950';
                          });
                        },
                      ),
                      ActionChip(
                        avatar: const Icon(Icons.place_rounded, size: 14),
                        label: const Text('Ruang Kuliah (Gedung Terpadu)', style: TextStyle(fontSize: 10.5)),
                        onPressed: () {
                          setDialogState(() {
                            latController.text = '5.198100';
                            lonController.text = '96.703100';
                          });
                        },
                      ),
                      ActionChip(
                        avatar: const Icon(Icons.place_rounded, size: 14),
                        label: const Text('Gedung BAA / Rektorat', style: TextStyle(fontSize: 10.5)),
                        onPressed: () {
                          setDialogState(() {
                            latController.text = '5.198500';
                            lonController.text = '96.703500';
                          });
                        },
                      ),
                    ],
                  ),
                  const SizedBox(height: 14),

                  // Lat & Lon Fields
                  Row(
                    children: [
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            const Text('Latitude GPS:', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w600)),
                            const SizedBox(height: 6),
                            TextField(
                              controller: latController,
                              keyboardType: const TextInputType.numberWithOptions(decimal: true),
                              style: const TextStyle(fontSize: 12, fontFamily: 'monospace'),
                              decoration: InputDecoration(
                                prefixIcon: const Icon(Icons.location_on_outlined, size: 16),
                                contentPadding: const EdgeInsets.symmetric(horizontal: 8, vertical: 8),
                                border: OutlineInputBorder(borderRadius: BorderRadius.circular(8)),
                              ),
                            ),
                          ],
                        ),
                      ),
                      const SizedBox(width: 8),
                      Expanded(
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            const Text('Longitude GPS:', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w600)),
                            const SizedBox(height: 6),
                            TextField(
                              controller: lonController,
                              keyboardType: const TextInputType.numberWithOptions(decimal: true),
                              style: const TextStyle(fontSize: 12, fontFamily: 'monospace'),
                              decoration: InputDecoration(
                                prefixIcon: const Icon(Icons.explore_outlined, size: 16),
                                contentPadding: const EdgeInsets.symmetric(horizontal: 8, vertical: 8),
                                border: OutlineInputBorder(borderRadius: BorderRadius.circular(8)),
                              ),
                            ),
                          ],
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 16),

                  // Radius Selection
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      const Text('Radius Validasi Geofence:', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w600)),
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                        decoration: BoxDecoration(
                          color: const Color(0xFFDCFCE7),
                          borderRadius: BorderRadius.circular(6),
                        ),
                        child: Text(
                          '${selectedRadius.toInt()} Meter',
                          style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w800, color: Color(0xFF15803D)),
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 6),
                  Wrap(
                    spacing: 6,
                    children: [15.0, 25.0, 30.0, 50.0, 100.0].map((r) {
                      final isSel = selectedRadius == r;
                      return ChoiceChip(
                        label: Text('${r.toInt()}m', style: TextStyle(fontSize: 11, fontWeight: isSel ? FontWeight.w700 : FontWeight.w500)),
                        selected: isSel,
                        selectedColor: themeColor.withValues(alpha: 0.2),
                        onSelected: (val) {
                          if (val) {
                            setDialogState(() {
                              selectedRadius = r;
                            });
                          }
                        },
                      );
                    }).toList(),
                  ),
                ],
              ),
            ),
            actions: [
              TextButton(
                onPressed: () => Navigator.pop(ctx),
                child: const Text('Batal'),
              ),
              ElevatedButton.icon(
                style: ElevatedButton.styleFrom(
                  backgroundColor: themeColor,
                  foregroundColor: Colors.white,
                ),
                icon: const Icon(Icons.check_rounded, size: 16),
                label: const Text('Simpan Lokasi'),
                onPressed: () {
                  final newLat = double.tryParse(latController.text.trim()) ?? cls.roomLatitude;
                  final newLon = double.tryParse(lonController.text.trim()) ?? cls.roomLongitude;
                  final newRoomName = roomNameController.text.trim().isNotEmpty
                      ? roomNameController.text.trim()
                      : cls.roomName;

                  repo.updateClassRoomLocation(
                    classId: cls.id,
                    roomName: newRoomName,
                    roomLatitude: newLat,
                    roomLongitude: newLon,
                    roomRadiusMeters: selectedRadius,
                  );

                  Navigator.pop(ctx);
                  setState(() {});
                  ScaffoldMessenger.of(context).showSnackBar(
                    SnackBar(
                      content: Text('Lokasi & Radius ${cls.courseName} berhasil diperbarui!'),
                      backgroundColor: const Color(0xFF15803D),
                    ),
                  );
                },
              ),
            ],
          );
        },
      ),
    );
  }

  Widget _buildCoordItem(String label, String value) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 3.0),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Expanded(
            flex: 4,
            child: Text(
              label,
              style: const TextStyle(fontSize: 12, color: AppColors.textSecondary, fontWeight: FontWeight.w500),
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            flex: 5,
            child: Text(
              value,
              textAlign: TextAlign.end,
              style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: Color(0xFF0F172A)),
            ),
          ),
        ],
      ),
    );
  }

  // ----------------------------------------------------
  // Tab 5: Verifikasi Bukti Digital & Peninjauan Sanggahan
  // ----------------------------------------------------
  Widget _buildDisputesAndVerificationTab(
    BuildContext context,
    UserModel adminUser,
    List<AttendanceModel> pendingDisputes,
    AttendanceRepository repo,
  ) {
    final dateFormatter = DateFormat('dd MMM yyyy, HH:mm WIB');

    return SingleChildScrollView(
      padding: const EdgeInsets.all(AppDimensions.spaceMD),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          // 1. Modul Verifikasi Kode Bukti Digital
          Container(
            padding: const EdgeInsets.all(AppDimensions.spaceLG),
            decoration: BoxDecoration(
              color: Colors.white,
              borderRadius: BorderRadius.circular(AppDimensions.radiusLG),
              border: Border.all(color: AppColors.border),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: const [
                    Icon(Icons.verified_rounded, color: AppColors.primary, size: 20),
                    SizedBox(width: 8),
                    Text(
                      'Verifikasi Kode Bukti Presensi (Prodi / BAA)',
                      style: TextStyle(fontSize: 15, fontWeight: FontWeight.w700),
                    ),
                  ],
                ),
                const SizedBox(height: 6),
                const Text(
                  'Masukkan kode bukti digital mahasiswa untuk memverifikasi keaslian presensi dan integritas rantai hash audit.',
                  style: TextStyle(fontSize: 12, color: AppColors.textSecondary, height: 1.35),
                ),
                const SizedBox(height: AppDimensions.spaceMD),
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: _proofVerifyController,
                        textCapitalization: TextCapitalization.characters,
                        decoration: const InputDecoration(
                          hintText: 'Contoh: ALM-XXXX-XXXX-XXXX',
                          prefixIcon: Icon(Icons.qr_code_2_rounded, size: 20),
                          contentPadding: EdgeInsets.symmetric(horizontal: 12, vertical: 12),
                          border: OutlineInputBorder(),
                        ),
                      ),
                    ),
                    const SizedBox(width: AppDimensions.spaceSM),
                    ElevatedButton.icon(
                      style: ElevatedButton.styleFrom(
                        backgroundColor: AppColors.primary,
                        foregroundColor: Colors.white,
                        elevation: 0,
                        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                      ),
                      icon: const Icon(Icons.search_rounded, size: 18),
                      label: const Text('Verifikasi'),
                      onPressed: () {
                        final code = _proofVerifyController.text.trim();
                        if (code.isEmpty) return;
                        setState(() {
                          _proofVerificationResult = repo.verifyAttendanceProofCode(code);
                        });
                      },
                    ),
                  ],
                ),

                // Hasil Verifikasi Kriptografis
                if (_proofVerificationResult != null) ...[
                  const SizedBox(height: AppDimensions.spaceMD),
                  Container(
                    padding: const EdgeInsets.all(AppDimensions.spaceMD),
                    decoration: BoxDecoration(
                      color: _proofVerificationResult!['found'] == true
                          ? (_proofVerificationResult!['isChainValid'] == true ? AppColors.successBg : AppColors.errorBg)
                          : AppColors.background,
                      borderRadius: BorderRadius.circular(AppDimensions.radiusMD),
                      border: Border.all(
                        color: _proofVerificationResult!['found'] == true
                            ? (_proofVerificationResult!['isChainValid'] == true ? AppColors.success : AppColors.error)
                            : AppColors.border,
                      ),
                    ),
                    child: _proofVerificationResult!['found'] == true
                        ? Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Row(
                                children: [
                                  Icon(
                                    _proofVerificationResult!['isChainValid'] == true
                                        ? Icons.check_circle_rounded
                                        : Icons.warning_rounded,
                                    color: _proofVerificationResult!['isChainValid'] == true
                                        ? AppColors.success
                                        : AppColors.error,
                                    size: 20,
                                  ),
                                  const SizedBox(width: 8),
                                  Expanded(
                                    child: Text(
                                      _proofVerificationResult!['message'],
                                      style: TextStyle(
                                        fontSize: 13,
                                        fontWeight: FontWeight.w700,
                                        color: _proofVerificationResult!['isChainValid'] == true
                                            ? AppColors.success
                                            : AppColors.error,
                                      ),
                                    ),
                                  ),
                                ],
                              ),
                              const Divider(height: 16),
                              _buildCoordItem('Nama Mahasiswa', _proofVerificationResult!['studentName']),
                              _buildCoordItem('NPM Mahasiswa', _proofVerificationResult!['studentNpm']),
                              _buildCoordItem('Status Saat Ini', _proofVerificationResult!['status']),
                              _buildCoordItem('Status Awal (Pindai)', _proofVerificationResult!['initialStatus']),
                              _buildCoordItem(
                                'Waktu Presensi Server',
                                dateFormatter.format(_proofVerificationResult!['serverTimestamp']),
                              ),
                              _buildCoordItem(
                                'Rantai Hash Audit Log',
                                '${_proofVerificationResult!["auditLogsCount"]} Perubahan (Integritas Terverifikasi)',
                              ),
                              if (_proofVerificationResult!['isFlagged'] == true) ...[
                                const SizedBox(height: 6),
                                Container(
                                  padding: const EdgeInsets.all(6),
                                  decoration: BoxDecoration(
                                    color: AppColors.warningBg,
                                    borderRadius: BorderRadius.circular(4),
                                  ),
                                  child: Text(
                                    'Catatan Anomali: ${_proofVerificationResult!["flagReason"]}',
                                    style: const TextStyle(fontSize: 11, color: AppColors.warning, fontWeight: FontWeight.w600),
                                  ),
                                ),
                              ],
                            ],
                          )
                        : Text(
                            _proofVerificationResult!['message'],
                            style: const TextStyle(color: AppColors.error, fontSize: 13, fontWeight: FontWeight.w600),
                          ),
                  ),
                ],
              ],
            ),
          ),

          const SizedBox(height: AppDimensions.spaceLG),

          // 2. Daftar Sanggahan Kehadiran Mahasiswa
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Text(
                'Permohonan Sanggahan Mahasiswa (${pendingDisputes.length})',
                style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.w700),
              ),
              if (pendingDisputes.isNotEmpty)
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                  decoration: BoxDecoration(
                    color: AppColors.warningBg,
                    borderRadius: BorderRadius.circular(4),
                  ),
                  child: const Text(
                    'Perlu Tinjauan Prodi',
                    style: TextStyle(fontSize: 11, color: AppColors.warning, fontWeight: FontWeight.w700),
                  ),
                ),
            ],
          ),
          const SizedBox(height: AppDimensions.spaceSM),

          if (pendingDisputes.isEmpty)
            Container(
              padding: const EdgeInsets.all(AppDimensions.spaceXL),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(AppDimensions.radiusLG),
                border: Border.all(color: AppColors.border),
              ),
              child: Column(
                children: const [
                  Icon(Icons.check_circle_outline_rounded, color: AppColors.success, size: 40),
                  SizedBox(height: 8),
                  Text(
                    'Tidak Ada Sanggahan Tertunda',
                    style: TextStyle(fontSize: 14, fontWeight: FontWeight.w700),
                  ),
                  SizedBox(height: 4),
                  Text(
                    'Seluruh kehadiran dan perubahan status mahasiswa dalam kondisi harmonis tanpa sengketa.',
                    textAlign: TextAlign.center,
                    style: TextStyle(fontSize: 12, color: AppColors.textSecondary),
                  ),
                ],
              ),
            )
          else
            ...pendingDisputes.map(
              (dispute) => Container(
                margin: const EdgeInsets.only(bottom: AppDimensions.spaceMD),
                padding: const EdgeInsets.all(AppDimensions.spaceMD),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(AppDimensions.radiusLG),
                  border: Border.all(color: AppColors.warning.withValues(alpha: 0.5)),
                ),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Expanded(
                          child: Text(
                            '${dispute.studentName} (NPM: ${dispute.studentNpm})',
                            style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w700),
                            overflow: TextOverflow.ellipsis,
                          ),
                        ),
                        const SizedBox(width: 8),
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                          decoration: BoxDecoration(
                            color: AppColors.primary.withValues(alpha: 0.08),
                            borderRadius: BorderRadius.circular(4),
                          ),
                          child: Text(
                            dispute.proofCode,
                            style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w800, fontFamily: 'monospace'),
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 6),
                    Text(
                      'Sesi: ${dispute.sessionId.replaceAll("ses_", "").toUpperCase()}',
                      style: const TextStyle(fontSize: 12, color: AppColors.textSecondary),
                    ),
                    const Divider(height: 16),
                    Text(
                      'Perubahan oleh Dosen: ${dispute.initialStatus.displayName.toUpperCase()} → ${dispute.status.displayName.toUpperCase()}',
                      style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: AppColors.error),
                    ),
                    Text(
                      'Alasan Dosen: "${dispute.editReason ?? '-'}"',
                      style: const TextStyle(fontSize: 11, color: AppColors.textSecondary, fontStyle: FontStyle.italic),
                    ),
                    const SizedBox(height: 6),
                    Container(
                      padding: const EdgeInsets.all(8),
                      decoration: BoxDecoration(
                        color: const Color(0xFFF1F5F9),
                        borderRadius: BorderRadius.circular(6),
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          const Text(
                            'Alasan Sanggahan Mahasiswa:',
                            style: TextStyle(fontSize: 11, fontWeight: FontWeight.w700, color: AppColors.textPrimary),
                          ),
                          const SizedBox(height: 2),
                          Text(
                            dispute.disputeReason ?? '-',
                            style: const TextStyle(fontSize: 12, color: AppColors.textPrimary),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(height: AppDimensions.spaceMD),

                    // Tombol Aksi Admin Prodi
                    Row(
                      children: [
                        Expanded(
                          child: OutlinedButton(
                            style: OutlinedButton.styleFrom(
                              foregroundColor: AppColors.error,
                              side: const BorderSide(color: AppColors.error),
                            ),
                            onPressed: () {
                              _showDisputeResolutionDialog(context, dispute, false, repo, adminUser);
                            },
                            child: const Text('Tolak Sanggahan', style: TextStyle(fontSize: 12)),
                          ),
                        ),
                        const SizedBox(width: AppDimensions.spaceSM),
                        Expanded(
                          child: ElevatedButton(
                            style: ElevatedButton.styleFrom(
                              backgroundColor: AppColors.primary,
                              foregroundColor: Colors.white,
                              elevation: 0,
                            ),
                            onPressed: () {
                              _showDisputeResolutionDialog(context, dispute, true, repo, adminUser);
                            },
                            child: const Text('Terima & Pulihkan Hadir', style: TextStyle(fontSize: 12)),
                          ),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
            ),
        ],
      ),
    );
  }

  void _showDisputeResolutionDialog(
    BuildContext context,
    AttendanceModel dispute,
    bool isApproved,
    AttendanceRepository repo,
    UserModel adminUser,
  ) {
    final notesController = TextEditingController(
      text: isApproved ? 'Bukti fisik/surat tugas tervalidasi oleh Prodi.' : 'Dosen pengampu telah mengonfirmasi ketidakhadiran fisik.',
    );

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(isApproved ? 'Terima Sanggahan Mahasiswa' : 'Tolak Sanggahan Mahasiswa'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              isApproved
                  ? 'Status kehadiran mahasiswa akan dipulihkan kembali ke HADIR dan dicatat ke dalam rantai hash audit.'
                  : 'Status akan tetap dan mahasiswa akan menerima pemberitahuan penolakan.',
              style: const TextStyle(fontSize: 12, color: AppColors.textSecondary),
            ),
            const SizedBox(height: 12),
            const Text('Catatan Keputusan Admin / Prodi:', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700)),
            const SizedBox(height: 6),
            TextField(
              controller: notesController,
              maxLines: 2,
              decoration: const InputDecoration(border: OutlineInputBorder(), contentPadding: EdgeInsets.all(8)),
            ),
          ],
        ),
        actions: [
          TextButton(onPressed: () => Navigator.of(ctx).pop(), child: const Text('Batal')),
          ElevatedButton(
            style: ElevatedButton.styleFrom(
              backgroundColor: isApproved ? AppColors.primary : AppColors.error,
              foregroundColor: Colors.white,
            ),
            onPressed: () {
              final notes = notesController.text.trim();
              repo.resolveAttendanceDispute(
                attendanceId: dispute.id,
                isApproved: isApproved,
                resolutionNotes: notes,
                adminName: '${adminUser.name} (${adminUser.adminScope?.displayName ?? "Admin"})',
              );
              Navigator.of(ctx).pop();
              setState(() {});
              ScaffoldMessenger.of(context).showSnackBar(
                SnackBar(
                  content: Text(isApproved ? 'Sanggahan diterima & status dipulihkan!' : 'Sanggahan telah ditolak.'),
                  backgroundColor: isApproved ? AppColors.success : AppColors.error,
                ),
              );
            },
            child: const Text('Simpan Keputusan'),
          ),
        ],
      ),
    );
  }
}

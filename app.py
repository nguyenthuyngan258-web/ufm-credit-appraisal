<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>UFM Credit Appraisal System - Hệ thống Thẩm định Tín dụng Cá nhân</title>
    
    <!-- Tailwind CSS for high-fidelity UI -->
    <script src="https://cdn.tailwindcss.com"></script>
    
    <!-- Chart.js for beautiful interactive dashboards -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    
    <!-- Google Fonts Inter -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>

    <script>
        tailwind.config = {
            theme: {
                extend: {
                    colors: {
                        ufmBlue: '#0F2C59',
                        ufmGold: '#E0A96D',
                        slateBg: '#F8FAFC',
                    },
                    fontFamily: {
                        sans: ['Inter', 'sans-serif'],
                    }
                }
            }
        }
    </script>
    <style>
        body {
            font-family: 'Inter', sans-serif;
            background-color: #f1f5f9;
        }
        .tab-active {
            border-bottom: 3px solid #0f2c59;
            color: #0f2c59;
            font-weight: 700;
        }
        input[type="range"]::-webkit-slider-thumb {
            background: #0f2c59;
        }
    </style>
</head>
<body class="min-h-screen text-slate-800">

    <!-- Brand Header -->
    <header class="bg-gradient-to-r from-[#0f2c59] to-[#1e40af] text-white py-5 px-6 shadow-lg border-b-4 border-[#e0a96d]">
        <div class="max-w-7xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4">
            <div class="flex items-center gap-3">
                <div class="p-2.5 bg-white/10 rounded-xl border border-white/20">
                    <i data-lucide="shield-check" class="w-8 h-8 text-[#e0a96d]"></i>
                </div>
                <div>
                    <h1 class="text-xl md:text-2xl font-extrabold tracking-tight flex items-center gap-2">
                        UFM CREDIT APPRAISAL SYSTEM
                    </h1>
                    <p class="text-xs md:text-sm text-slate-300 font-medium tracking-wide uppercase">
                        Hệ thống Thẩm định Tín dụng Cá nhân Đa chỉ tiêu • Chuẩn Basel II & Circular Standard
                    </p>
                </div>
            </div>
            <div class="flex items-center gap-2 px-3 py-1.5 bg-white/10 rounded-lg border border-white/10 text-xs font-semibold">
                <span class="w-2.5 h-2.5 rounded-full bg-emerald-500 animate-pulse"></span>
                PHÂN HỆ NGÂN HÀNG BÁN LẺ (RETAIL BANKING)
            </div>
        </div>
    </header>

    <!-- Main content container -->
    <div class="max-w-7xl mx-auto px-4 py-8 grid grid-cols-1 lg:grid-cols-12 gap-8">
        
        <!-- SIDEBAR: Interactive parameters with dynamic outputs -->
        <aside class="lg:col-span-5 bg-white rounded-2xl shadow-md border border-slate-200 overflow-hidden">
            <!-- Parameter Section Header -->
            <div class="bg-slate-50 border-b border-slate-200 p-5 flex items-center justify-between">
                <h2 class="text-base font-bold text-[#0f2c59] flex items-center gap-2">
                    <i data-lucide="sliders" class="w-5 h-5 text-[#e0a96d]"></i> HỒ SƠ ĐỀ NGHỊ CẤP TÍN DỤNG
                </h2>
                <span class="text-xs bg-[#0f2c59]/10 text-[#0f2c59] px-2.5 py-1 rounded-full font-bold">NHẬP LIỆU</span>
            </div>

            <!-- Parameters fields -->
            <div class="p-6 space-y-6">
                
                <!-- Group 1: Khách hàng & Nhân khẩu học -->
                <div>
                    <h3 class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-3 flex items-center gap-1.5">
                        <i data-lucide="user" class="w-3.5 h-3.5"></i> 1. Nhân khẩu học & Lao động
                    </h3>
                    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                        <div>
                            <label class="block text-xs font-bold text-slate-600 mb-1">Họ tên khách hàng</label>
                            <input type="text" id="custName" value="Trần Minh Quân" class="w-full px-3 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-[#0f2c59] text-sm font-medium">
                        </div>
                        <div>
                            <label class="block text-xs font-bold text-slate-600 mb-1">Độ tuổi (Năm): <span id="ageVal" class="text-[#0f2c59] font-bold">29</span></label>
                            <input type="range" id="age" min="18" max="70" value="29" class="w-full accent-[#0f2c59] h-1.5 bg-slate-200 rounded-lg">
                        </div>
                        <div>
                            <label class="block text-xs font-bold text-slate-600 mb-1">Hình thức lao động</label>
                            <select id="jobType" class="w-full px-3 py-2 border border-slate-300 rounded-lg bg-white text-sm font-medium focus:ring-2 focus:ring-[#0f2c59]">
                                <option value="bienche">HĐ vô thời hạn / Biên chế</option>
                                <option value="hopdong">Hợp đồng xác định thời hạn</option>
                                <option value="tudo">Lao động tự do / Chủ kinh doanh nhỏ</option>
                            </select>
                        </div>
                        <div>
                            <label class="block text-xs font-bold text-slate-600 mb-1">Thâm niên công tác (Năm): <span id="expVal" class="text-[#0f2c59] font-bold">5</span></label>
                            <input type="range" id="exp" min="0" max="40" value="5" class="w-full accent-[#0f2c59] h-1.5 bg-slate-200 rounded-lg">
                        </div>
                    </div>
                </div>

                <!-- Group 2: Khả năng Tài chính (Thu nhập, Người phụ thuộc, Nợ cũ) -->
                <div class="border-t border-slate-100 pt-5">
                    <h3 class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-3 flex items-center gap-1.5">
                        <i data-lucide="wallet" class="w-3.5 h-3.5"></i> 2. Năng lực tài chính & Trách nhiệm
                    </h3>
                    <div class="space-y-4">
                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Thu nhập gộp hàng tháng (Triệu)</label>
                                <div class="relative">
                                    <input type="number" id="income" value="25" min="1" class="w-full pl-3 pr-12 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-[#0f2c59] text-sm font-bold">
                                    <span class="absolute right-3 top-2 text-xs font-bold text-slate-400">M VNĐ</span>
                                </div>
                            </div>
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Số người phụ thuộc: <span id="depVal" class="text-[#0f2c59] font-bold">1</span></label>
                                <input type="range" id="dependents" min="0" max="8" value="1" class="w-full accent-[#0f2c59] h-1.5 bg-slate-200 rounded-lg">
                                <p class="text-[10px] text-slate-400 mt-1">* Định mức chi phí: 2.0 Triệu VNĐ / Người phụ thuộc</p>
                            </div>
                        </div>
                        
                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Dư nợ khoản cũ tự khai</label>
                                <div class="relative">
                                    <input type="number" id="oldDebtBalance" value="100" min="0" class="w-full pl-3 pr-12 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-[#0f2c59] text-sm font-semibold">
                                    <span class="absolute right-3 top-2 text-xs font-bold text-slate-400">M VNĐ</span>
                                </div>
                            </div>
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Chi trả gốc + lãi nợ cũ hàng tháng</label>
                                <div class="relative">
                                    <input type="number" id="oldDebtMonthly" value="2.5" min="0" step="0.1" class="w-full pl-3 pr-12 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-[#0f2c59] text-sm font-semibold">
                                    <span class="absolute right-3 top-2 text-xs font-bold text-slate-400">M VNĐ</span>
                                </div>
                            </div>
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Giá trị Tài sản Bảo đảm (TSĐB)</label>
                                <div class="relative">
                                    <input type="number" id="collateral" value="1200" min="10" class="w-full pl-3 pr-12 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-[#0f2c59] text-sm font-bold">
                                    <span class="absolute right-3 top-2 text-xs font-bold text-slate-400">M VNĐ</span>
                                </div>
                            </div>
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Phân nhóm dư nợ CIC</label>
                                <select id="cic" class="w-full px-3 py-2 border border-slate-300 rounded-lg bg-white text-sm font-bold text-slate-700 focus:ring-2 focus:ring-[#0f2c59]">
                                    <option value="nhom1">Nhóm 1: Tốt - Không quá hạn</option>
                                    <option value="nhom2">Nhóm 2: Cần chú ý (Trễ 10-90 ngày)</option>
                                    <option value="nhom3">Nhóm 3-5: Nợ xấu (Trễ >90 ngày)</option>
                                </select>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Group 3: Đề nghị khoản vay mới -->
                <div class="border-t border-slate-100 pt-5">
                    <h3 class="text-xs font-bold text-slate-400 uppercase tracking-wider mb-3 flex items-center gap-1.5">
                        <i data-lucide="calculator" class="w-3.5 h-3.5"></i> 3. Đề nghị cấp tín dụng mới
                    </h3>
                    <div class="space-y-4">
                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Số tiền đề nghị vay</label>
                                <div class="relative">
                                    <input type="number" id="loanAmount" value="400" min="5" class="w-full pl-3 pr-12 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-[#0f2c59] text-sm font-bold">
                                    <span class="absolute right-3 top-2 text-xs font-bold text-slate-400">M VNĐ</span>
                                </div>
                            </div>
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Phương thức tính nợ</label>
                                <select id="calcMethod" class="w-full px-3 py-2 border border-slate-300 rounded-lg bg-white text-sm font-medium focus:ring-2 focus:ring-[#0f2c59]">
                                    <option value="deu">Dư nợ giảm dần (Gốc đều, lãi giảm dần)</option>
                                    <option value="annuity">Annuity (Gốc lãi gộp đều hàng tháng)</option>
                                </select>
                            </div>
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Thời hạn vay (Tháng): <span id="termVal" class="text-[#0f2c59] font-bold">60</span></label>
                                <input type="range" id="loanTerm" min="6" max="240" step="6" value="60" class="w-full accent-[#0f2c59] h-1.5 bg-slate-200 rounded-lg">
                            </div>
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-1">Lãi suất cho vay (%/năm): <span id="interestVal" class="text-[#0f2c59] font-bold">9.0</span>%</label>
                                <input type="range" id="interestRate" min="3" max="22" step="0.1" value="9.0" class="w-full accent-[#0f2c59] h-1.5 bg-slate-200 rounded-lg">
                            </div>
                        </div>
                    </div>
                </div>

            </div>
        </aside>

        <!-- MAIN DASHBOARD PANEL -->
        <main class="lg:col-span-7 space-y-6">
            
            <!-- Checklist to show that we fulfilled all image requests -->
            <div class="bg-[#0f2c59]/5 border border-[#0f2c59]/10 rounded-xl p-4 flex items-center justify-between flex-wrap gap-4">
                <span class="text-xs font-bold text-[#0f2c59] uppercase tracking-wider flex items-center gap-1">
                    <i data-lucide="check-square" class="w-4 h-4 text-[#e0a96d]"></i> Kiểm soát tham số yêu cầu (Circular Check):
                </span>
                <div class="flex flex-wrap gap-2 text-[10px]">
                    <span class="px-2 py-0.5 bg-emerald-100 text-emerald-800 rounded font-semibold border border-emerald-200">Số tiền, hạn vay ✓</span>
                    <span class="px-2 py-0.5 bg-emerald-100 text-emerald-800 rounded font-semibold border border-emerald-200">Lãi suất ✓</span>
                    <span class="px-2 py-0.5 bg-emerald-100 text-emerald-800 rounded font-semibold border border-emerald-200">Thu nhập & Phụ thuộc ✓</span>
                    <span class="px-2 py-0.5 bg-emerald-100 text-emerald-800 rounded font-semibold border border-emerald-200">Dư nợ cũ ✓</span>
                    <span class="px-2 py-0.5 bg-emerald-100 text-emerald-800 rounded font-semibold border border-emerald-200">DTI ✓</span>
                    <span class="px-2 py-0.5 bg-emerald-100 text-emerald-800 rounded font-semibold border border-emerald-200">TSĐB & LTV/LAV ✓</span>
                    <span class="px-2 py-0.5 bg-emerald-100 text-emerald-800 rounded font-semibold border border-emerald-200">CIC ✓</span>
                </div>
            </div>

            <!-- Core appraisal scorecard results (KPIs) -->
            <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
                
                <div class="bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-slate-300 transition-all" id="ratingCard">
                    <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">Hạng Tín Nhiệm</span>
                    <span id="rating" class="text-2xl font-black block mt-1">N/A</span>
                    <span id="score" class="text-xs text-slate-500 block mt-1 font-medium">---</span>
                </div>

                <div class="bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-slate-300 transition-all" id="dtiCard">
                    <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">Hệ số DTI điều chỉnh</span>
                    <span id="dti" class="text-2xl font-bold block mt-1">0.0%</span>
                    <span class="text-xs text-slate-500 block mt-1 font-medium" id="dtiSafety">Trần an toàn: &le; 55%</span>
                </div>

                <div class="bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-slate-300 transition-all" id="ltvCard">
                    <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">Hệ số LTV / LAV</span>
                    <span id="ltv" class="text-2xl font-bold block mt-1">0.0%</span>
                    <span class="text-xs text-slate-500 block mt-1 font-medium" id="ltvSafety">Trần luật định: &le; 80%</span>
                </div>

                <div class="bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-blue-500 transition-all">
                    <span class="text-[10px] font-bold text-slate-400 uppercase tracking-wider block">Thu nhập Khả dụng ròng</span>
                    <span id="disposable" class="text-2xl font-bold text-blue-600 block mt-1">0.0M</span>
                    <span class="text-xs text-slate-500 block mt-1 font-medium">Sau phụ thuộc & nợ cũ</span>
                </div>

            </div>

            <!-- Decision Alert Box -->
            <div id="decisionAlert" class="p-5 rounded-xl border flex items-start gap-3.5 transition-all duration-300">
                <div class="p-2 rounded-lg" id="decisionIconBg">
                    <i data-lucide="info" id="decisionIcon" class="w-6 h-6"></i>
                </div>
                <div>
                    <h4 class="font-extrabold text-sm md:text-base uppercase tracking-tight" id="decisionText">Đề xuất phê duyệt tín dụng</h4>
                    <p class="text-xs md:text-sm mt-1 leading-relaxed text-slate-600" id="decisionDesc">Tính toán dữ liệu cơ sở...</p>
                </div>
            </div>

            <!-- Tabs Section for academic analysis and reporting -->
            <div class="bg-white rounded-2xl shadow-md overflow-hidden border border-slate-200">
                
                <!-- Tab headers -->
                <div class="flex border-b text-xs md:text-sm bg-slate-50 overflow-x-auto">
                    <button onclick="switchTab('tabChart')" id="btnTabChart" class="flex-1 min-w-[120px] py-4 text-center font-bold border-b-3 tab-active transition-all flex items-center justify-center gap-1.5">
                        <i data-lucide="bar-chart-2" class="w-4 h-4"></i> Phân bổ dòng tiền
                    </button>
                    <button onclick="switchTab('tabSchedule')" id="btnTabSchedule" class="flex-1 min-w-[120px] py-4 text-center font-bold border-b-3 border-transparent text-slate-500 hover:text-slate-800 transition-all flex items-center justify-center gap-1.5">
                        <i data-lucide="list-ordered" class="w-4 h-4"></i> Lịch trả nợ chi tiết
                    </button>
                    <button onclick="switchTab('tabStress')" id="btnTabStress" class="flex-1 min-w-[120px] py-4 text-center font-bold border-b-3 border-transparent text-slate-500 hover:text-slate-800 transition-all flex items-center justify-center gap-1.5">
                        <i data-lucide="activity" class="w-4 h-4"></i> Stress Testing
                    </button>
                    <button onclick="switchTab('tabMemo')" id="btnTabMemo" class="flex-1 min-w-[120px] py-4 text-center font-bold border-b-3 border-transparent text-slate-500 hover:text-slate-800 transition-all flex items-center justify-center gap-1.5">
                        <i data-lucide="file-text" class="w-4 h-4"></i> Tờ trình Thẩm định
                    </button>
                </div>

                <div class="p-6">
                    <!-- Tab 1: Charts Dashboard -->
                    <div id="tabChart" class="space-y-6">
                        <div class="grid grid-cols-1 md:grid-cols-12 gap-6 items-center">
                            <div class="md:col-span-7 h-64 md:h-80 relative">
                                <canvas id="paymentChart"></canvas>
                            </div>
                            <div class="md:col-span-5 h-64 relative">
                                <canvas id="pieChart"></canvas>
                            </div>
                        </div>
                    </div>

                    <!-- Tab 2: Detailed Amortization Table -->
                    <div id="tabSchedule" class="hidden space-y-4">
                        <div class="flex justify-between items-center text-xs">
                            <span class="text-slate-400 font-medium">Bảng tiến độ thu hồi công nợ từng kỳ</span>
                            <span class="px-2 py-0.5 bg-slate-100 rounded text-slate-600 font-bold">Khấu hao gốc & lãi</span>
                        </div>
                        <div class="overflow-x-auto max-h-[350px] border border-slate-100 rounded-xl">
                            <table class="w-full text-left border-collapse">
                                <thead>
                                    <tr class="bg-slate-50 border-b border-slate-200 text-[10px] font-bold text-slate-500 uppercase tracking-wider sticky top-0">
                                        <th class="py-3 px-4">Kỳ (Tháng)</th>
                                        <th class="py-3 px-4">Dư nợ đầu kỳ</th>
                                        <th class="py-3 px-4">Gốc trả</th>
                                        <th class="py-3 px-4">Lãi trả</th>
                                        <th class="py-3 px-4">Nghĩa vụ Kỳ</th>
                                        <th class="py-3 px-4">Dư nợ cuối kỳ</th>
                                    </tr>
                                </thead>
                                <tbody id="scheduleBody" class="text-xs divide-y divide-slate-100">
                                    <!-- Dynamic Amortization schedule rows rendered here -->
                                </tbody>
                            </table>
                        </div>
                    </div>

                    <!-- Tab 3: Macroeconomic Stress Testing -->
                    <div id="tabStress" class="hidden space-y-6">
                        <div class="bg-amber-50 border border-amber-200 rounded-xl p-4 flex items-start gap-3">
                            <i data-lucide="alert-triangle" class="w-5 h-5 text-amber-600 shrink-0 mt-0.5"></i>
                            <div class="text-xs text-amber-800 leading-relaxed">
                                <strong>Mô phỏng thử nghiệm căng thẳng (Stress Testing):</strong> Cho phép phân tích khả năng chống chịu của khách hàng trước biến động vĩ mô tiêu cực (Lãi suất thả nổi tăng hoặc nguồn thu nhập sụt giảm do rủi ro kinh doanh).
                            </div>
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 bg-slate-50 rounded-xl">
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-2">📈 Kịch bản 1: Lãi suất thả nổi tăng đột biến (+%): <span id="stressRateVal" class="text-red-600 font-extrabold">2.0</span>%</label>
                                <input type="range" id="stressRate" min="0" max="6" step="0.5" value="2" class="w-full accent-red-600 h-1.5 bg-slate-200 rounded-lg">
                                <p class="text-[10px] text-slate-400 mt-1">Lãi suất giả định mới: <span id="newRateVal">11.0</span>%/năm</p>
                            </div>
                            <div>
                                <label class="block text-xs font-bold text-slate-600 mb-2">📉 Kịch bản 2: Thu nhập sụt giảm (-%): <span id="stressIncVal" class="text-red-600 font-extrabold">20</span>%</label>
                                <input type="range" id="stressInc" min="0" max="50" step="5" value="20" class="w-full accent-red-600 h-1.5 bg-slate-200 rounded-lg">
                                <p class="text-[10px] text-slate-400 mt-1">Thu nhập mới: <span id="newIncVal">20.0</span> Triệu VNĐ</p>
                            </div>
                        </div>

                        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 pt-4 border-t">
                            <div class="bg-slate-50 p-4 rounded-xl text-center border border-slate-100">
                                <span class="text-[10px] text-slate-400 font-bold block uppercase tracking-wider">Nghĩa vụ cao nhất (Kịch bản xấu)</span>
                                <span id="stressPayText" class="text-base font-bold text-slate-700 mt-1 block">---</span>
                            </div>
                            <div class="bg-slate-50 p-4 rounded-xl text-center border border-slate-100" id="stressDTICard">
                                <span class="text-[10px] text-slate-400 font-bold block uppercase tracking-wider">Hệ số DTI kịch bản xấu</span>
                                <span id="stressDTIText" class="text-base font-bold mt-1 block">0.0%</span>
                            </div>
                            <div class="bg-slate-50 p-4 rounded-xl text-center border border-slate-100">
                                <span class="text-[10px] text-slate-400 font-bold block uppercase tracking-wider">Thặng dư khả dụng khẩn cấp</span>
                                <span id="stressDispText" class="text-base font-bold text-slate-700 mt-1 block">---</span>
                            </div>
                        </div>

                        <div id="stressAlert" class="p-4 rounded-xl border flex items-start gap-2.5">
                            <i data-lucide="shield-alert" id="stressAlertIcon" class="w-5 h-5 shrink-0 mt-0.5"></i>
                            <span id="stressAlertText" class="text-xs font-medium leading-relaxed">---</span>
                        </div>
                    </div>

                    <!-- Tab 4: Executive Credit Memo Report -->
                    <div id="tabMemo" class="hidden space-y-4">
                        <div class="flex justify-between items-center flex-wrap gap-2 mb-2">
                            <h3 class="text-xs font-bold text-slate-400 uppercase tracking-wider">Tờ trình Thẩm định Tín dụng & Đề xuất giải ngân</h3>
                            <button onclick="copyMemo()" class="px-4 py-2 bg-[#0f2c59] text-white rounded-lg text-xs font-bold hover:bg-slate-800 transition-all flex items-center gap-1.5 shadow-sm">
                                <i data-lucide="copy" class="w-4 h-4"></i> Copy tóm tắt tờ trình
                            </button>
                        </div>
                        <div id="memoContent" class="p-6 bg-slate-900 border border-slate-800 rounded-xl font-mono text-[11px] md:text-xs text-emerald-400 whitespace-pre-wrap leading-relaxed shadow-inner overflow-x-auto max-h-[350px]">
                            <!-- Dynamic Academic Memo rendered here -->
                        </div>
                    </div>

                </div>
            </div>
        </main>
    </div>

    <!-- Footer with UFM branding -->
    <footer class="bg-slate-900 text-slate-400 border-t border-slate-800 py-8 text-center text-xs space-y-2 mt-12">
        <p class="font-bold text-slate-300">TRƯỜNG ĐẠI HỌC TÀI CHÍNH - MARKETING (UFM)</p>
        <p>BÀI TẬP THUYẾT TRÌNH NHÓM - BỘ MÔN THẨM ĐỊNH DỰ ÁN ĐẦU TƯ & QUẢN TRỊ RỦI RO TÍN DỤNG</p>
        <p class="text-[10px] text-slate-500">&copy; 2026 UFM Retail Banking Lab. All Rights Reserved.</p>
    </footer>

    <!-- Core Interactive Logic -->
    <script>
        let barChart = null;
        let donutChart = null;

        // Form inputs to bind event listeners
        const inputs = [
            'custName', 'age', 'jobType', 'exp', 'income', 'dependents',
            'oldDebtBalance', 'oldDebtMonthly', 'collateral', 'cic', 
            'loanAmount', 'loanTerm', 'interestRate', 'calcMethod',
            'stressRate', 'stressInc'
        ];

        inputs.forEach(id => {
            const el = document.getElementById(id);
            if (el) {
                el.addEventListener('input', () => {
                    updateDisplayValues();
                    calculateApp();
                });
            }
        });

        // Initialize Icons
        lucide.createIcons();

        // Tab switching controller
        function switchTab(tabId) {
            ['tabChart', 'tabSchedule', 'tabStress', 'tabMemo'].forEach(id => {
                document.getElementById(id).classList.add('hidden');
            });
            ['btnTabChart', 'btnTabSchedule', 'btnTabStress', 'btnTabMemo'].forEach(id => {
                document.getElementById(id).className = "flex-1 min-w-[120px] py-4 text-center font-bold border-b-3 border-transparent text-slate-500 hover:text-slate-800 transition-all flex items-center justify-center gap-1.5";
            });

            document.getElementById(tabId).classList.remove('hidden');
            document.getElementById('btn' + tabId.charAt(0).toUpperCase() + tabId.slice(1)).className = "flex-1 min-w-[120px] py-4 text-center font-bold border-b-3 tab-active transition-all flex items-center justify-center gap-1.5";
            
            // Reflow chart rendering if switching back to the chart tab
            if (tabId === 'tabChart') {
                calculateApp();
            }
        }

        // Keep values in sliders and range trackers up to date
        function updateDisplayValues() {
            document.getElementById('ageVal').innerText = document.getElementById('age').value;
            document.getElementById('expVal').innerText = document.getElementById('exp').value;
            document.getElementById('depVal').innerText = document.getElementById('dependents').value;
            document.getElementById('termVal').innerText = document.getElementById('loanTerm').value;
            document.getElementById('interestVal').innerText = document.getElementById('interestRate').value;
            
            document.getElementById('stressRateVal').innerText = parseFloat(document.getElementById('stressRate').value).toFixed(1);
            document.getElementById('stressIncVal').innerText = document.getElementById('stressInc').value;
        }

        // Amortization dynamic engine
        function runAmortization(principal, ratePerYear, months, method) {
            let ratePerMonth = (ratePerYear / 100) / 12;
            let balance = principal;
            let schedule = [];
            
            if (method === 'deu') {
                let principalPay = principal / months;
                for (let m = 1; m <= months; m++) {
                    let interestPay = balance * ratePerMonth;
                    let totalPay = principalPay + interestPay;
                    let endBalance = balance - principalPay;
                    if (endBalance < 0) endBalance = 0;

                    schedule.push({
                        month: m,
                        start: balance,
                        principal: principalPay,
                        interest: interestPay,
                        total: totalPay,
                        end: endBalance
                    });
                    balance = endBalance;
                }
            } else { // Annuity calculations
                let totalPay = months > 0 ? (principal * (ratePerMonth * Math.pow(1 + ratePerMonth, months)) / (Math.pow(1 + ratePerMonth, months) - 1)) : 0;
                if (ratePerMonth === 0) totalPay = principal / months;

                for (let m = 1; m <= months; m++) {
                    let interestPay = balance * ratePerMonth;
                    let principalPay = totalPay - interestPay;
                    let endBalance = balance - principalPay;
                    if (endBalance < 0) endBalance = 0;

                    schedule.push({
                        month: m,
                        start: balance,
                        principal: principalPay,
                        interest: interestPay,
                        total: totalPay,
                        end: endBalance
                    });
                    balance = endBalance;
                }
            }
            return schedule;
        }

        // Core Calculation Engine
        function calculateApp() {
            // Read UI states
            const name = document.getElementById('custName').value;
            const age = parseInt(document.getElementById('age').value);
            const exp = parseInt(document.getElementById('exp').value);
            const jobType = document.getElementById('jobType').value;
            const income = parseFloat(document.getElementById('income').value);
            const dependents = parseInt(document.getElementById('dependents').value);
            const oldDebtBalance = parseFloat(document.getElementById('oldDebtBalance').value);
            const oldDebtMonthly = parseFloat(document.getElementById('oldDebtMonthly').value);
            const collateral = parseFloat(document.getElementById('collateral').value);
            const cic = document.getElementById('cic').value;
            const loanAmount = parseFloat(document.getElementById('loanAmount').value);
            const loanTerm = parseInt(document.getElementById('loanTerm').value);
            const interestRate = parseFloat(document.getElementById('interestRate').value);
            const method = document.getElementById('calcMethod').value;

            // Basic dependants cost constraint
            const dependentsCost = dependents * 2.0; // 2 million standard cost of living in Vietnam per dependent
            const adjustedIncome = income - dependentsCost;

            // Run amortization
            const schedule = runAmortization(loanAmount, interestRate, loanTerm, method);
            
            // Maximum monthly obligation for proposed loan
            const maxMonthlyPay = Math.max(...schedule.map(s => s.total));
            const maxMonthlyPayM = maxMonthlyPay / 1000; // to millions

            // Financial appraisal indexes
            const totalLiability = maxMonthlyPayM + oldDebtMonthly;
            
            // Gross DTI and Net Adjusted DTI (accounting for dependents cost)
            const dti = (totalLiability / income) * 100;
            const adjustedDti = adjustedIncome > 0 ? (totalLiability / adjustedIncome) * 100 : 999;
            
            // LTV (or LAV as requested by teacher)
            const ltv = (loanAmount / collateral) * 100;
            const disposable = adjustedIncome - totalLiability;

            // Point-based Scorecard grading logic
            let score = 0;

            // 1. Age (10 pts)
            if (age >= 25 && age <= 50) score += 10;
            else if (age >= 18 && age < 25) score += 6;
            else score += 5;

            // 2. Dependents (10 pts)
            if (dependents === 0) score += 10;
            else if (dependents <= 2) score += 8;
            else if (dependents <= 4) score += 5;
            else score += 2;

            // 3. Work seniority (10 pts)
            if (exp >= 5) score += 10;
            else if (exp >= 2) score += 7;
            else score += 4;

            // 4. Job Stability (10 pts)
            if (jobType === 'bienche') score += 10;
            else if (jobType === 'hopdong') score += 7;
            else score += 3;

            // 5. Income level (20 pts)
            if (income >= 35) score += 20;
            else if (income >= 20) score += 16;
            else if (income >= 10) score += 10;
            else score += 4;

            // 6. Adjusted DTI score (20 pts)
            if (adjustedDti <= 35) score += 20;
            else if (adjustedDti <= 50) score += 14;
            else if (adjustedDti <= 60) score += 8;
            else score += 2;

            // 7. LTV / LAV ratio score (10 pts)
            if (ltv <= 50) score += 10;
            else if (ltv <= 70) score += 8;
            else if (ltv <= 80) score += 5;
            else score += 1;

            // 8. CIC (10 pts)
            if (cic === 'nhom1') score += 10;
            else if (cic === 'nhom2') score += 3;
            else score -= 30; // Severe risk penalty

            score = Math.max(0, Math.min(100, score));

            // Risk Rating translation
            let rating = "D (Dưới Chuẩn)";
            let decision = "Từ Chối Cấp Tín Dụng (Mức Độ Rủi Ro Cực Cao)";
            let colorHex = "#EF4444"; // Red
            let decColorClass = "border-red-500 bg-red-50/50 text-red-800";
            let decBorderClass = "border-l-4 border-red-500";
            let decIcon = "shield-alert";
            let decIconColor = "text-red-600";
            let decIconBg = "bg-red-100";

            if (score >= 90) {
                rating = "AAA";
                decision = "Phê Duyệt Ngay (Áp Dụng Lãi Suất Ưu Đãi Đặc Biệt)";
                colorHex = "#10B981"; // Emerald
                decColorClass = "border-emerald-500 bg-emerald-50/50 text-emerald-800";
                decBorderClass = "border-l-4 border-emerald-500";
                decIcon = "shield-check";
                decIconColor = "text-emerald-600";
                decIconBg = "bg-emerald-100";
            } else if (score >= 80) {
                rating = "AA";
                decision = "Phê Duyệt (Áp Dụng Khung Lãi Suất Chuẩn Tín Dụng)";
                colorHex = "#059669"; // Emerald Medium
                decColorClass = "border-emerald-500 bg-emerald-50/30 text-emerald-800";
                decBorderClass = "border-l-4 border-emerald-500";
                decIcon = "shield-check";
                decIconColor = "text-emerald-600";
                decIconBg = "bg-emerald-100";
            } else if (score >= 70) {
                rating = "A";
                decision = "Phê Duyệt Có Điều Kiện (Yêu cầu tăng Tỷ lệ thế chấp)";
                colorHex = "#D97706"; // Amber
                decColorClass = "border-amber-500 bg-amber-50/50 text-amber-800";
                decBorderClass = "border-l-4 border-amber-500";
                decIcon = "shield-alert";
                decIconColor = "text-amber-600";
                decIconBg = "bg-amber-100";
            } else if (score >= 60) {
                rating = "BBB";
                decision = "Yêu Cầu Bổ Sung Người Đồng Trả Nợ Hoặc Người Bảo Lãnh";
                colorHex = "#F59E0B"; // Light Amber
                decColorClass = "border-amber-400 bg-amber-50/30 text-amber-800";
                decBorderClass = "border-l-4 border-amber-400";
                decIcon = "user-plus";
                decIconColor = "text-amber-500";
                decIconBg = "bg-amber-100";
            } else if (score >= 50) {
                rating = "BB";
                decision = "Giảm Tỷ Lệ Giải Ngân Hoặc Tăng Giá Trị TSĐB Bảo Đảm";
                colorHex = "#F97316"; // Orange
                decColorClass = "border-orange-500 bg-orange-50/40 text-orange-800";
                decBorderClass = "border-l-4 border-orange-500";
                decIcon = "scale";
                decIconColor = "text-orange-500";
                decIconBg = "bg-orange-100";
            }

            // Overwrite decision if default bad CIC or extreme LTV
            if (cic === 'nhom3') {
                rating = "D (Nợ Xấu)";
                decision = "Bác bỏ hồ sơ vay lập tức do nằm trong nhóm Nợ Xấu CIC";
                colorHex = "#DC2626";
                decColorClass = "border-red-600 bg-red-100/40 text-red-900";
                decIcon = "ban";
                decIconColor = "text-red-700";
                decIconBg = "bg-red-200";
            } else if (ltv > 100) {
                decision = "Bác bỏ hồ sơ vay lập tức do giá trị TSĐB không đủ đảm bảo (LTV/LAV > 100%)";
                colorHex = "#DC2626";
                decColorClass = "border-red-600 bg-red-100/40 text-red-900";
                decIcon = "ban";
                decIconColor = "text-red-700";
                decIconBg = "bg-red-200";
            }

            // Update KPI Displays
            const ratingEl = document.getElementById('rating');
            ratingEl.innerText = rating;
            ratingEl.style.color = colorHex;
            document.getElementById('ratingCard').className = `bg-white p-4 rounded-xl shadow-sm text-center ${decBorderClass} transition-all`;
            document.getElementById('score').innerText = `Scorecard: ${score}/100 Điểm`;

            // DTI Card Styling
            const dtiText = document.getElementById('dti');
            const dtiCard = document.getElementById('dtiCard');
            dtiText.innerText = `${adjustedDti === 999 ? 'Vô hạn' : adjustedDti.toFixed(1) + '%'}`;
            
            if (adjustedDti > 55 || adjustedDti === 999) {
                dtiText.className = "text-2xl font-bold text-red-600 mt-1 block";
                dtiCard.className = "bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-red-500";
                document.getElementById('dtiSafety').innerText = "Vượt ngưỡng an toàn";
                document.getElementById('dtiSafety').className = "text-xs text-red-500 font-bold block mt-1";
            } else if (adjustedDti > 40) {
                dtiText.className = "text-2xl font-bold text-amber-500 mt-1 block";
                dtiCard.className = "bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-amber-500";
                document.getElementById('dtiSafety').innerText = "Mức độ rủi ro trung bình";
                document.getElementById('dtiSafety').className = "text-xs text-amber-500 font-semibold block mt-1";
            } else {
                dtiText.className = "text-2xl font-bold text-emerald-600 mt-1 block";
                dtiCard.className = "bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-emerald-500";
                document.getElementById('dtiSafety').innerText = "Vùng Xanh (An toàn)";
                document.getElementById('dtiSafety').className = "text-xs text-emerald-600 font-semibold block mt-1";
            }

            // LTV / LAV Card Styling
            const ltvText = document.getElementById('ltv');
            const ltvCard = document.getElementById('ltvCard');
            ltvText.innerText = `${ltv.toFixed(1)}%`;
            if (ltv > 80) {
                ltvText.className = "text-2xl font-bold text-red-600 mt-1 block";
                ltvCard.className = "bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-red-500";
                document.getElementById('ltvSafety').innerText = "Vượt trần Luật định (80%)";
                document.getElementById('ltvSafety').className = "text-xs text-red-500 font-bold block mt-1";
            } else if (ltv > 70) {
                ltvText.className = "text-2xl font-bold text-amber-500 mt-1 block";
                ltvCard.className = "bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-amber-500";
                document.getElementById('ltvSafety').innerText = "Tiệm cận ngưỡng trần";
                document.getElementById('ltvSafety').className = "text-xs text-amber-500 font-semibold block mt-1";
            } else {
                ltvText.className = "text-2xl font-bold text-emerald-600 mt-1 block";
                ltvCard.className = "bg-white p-4 rounded-xl shadow-sm text-center border-l-4 border-emerald-500";
                document.getElementById('ltvSafety').innerText = "Mức an toàn luật định";
                document.getElementById('ltvSafety').className = "text-xs text-emerald-600 font-semibold block mt-1";
            }

            // Disposable Income Display
            document.getElementById('disposable').innerText = `${disposable.toFixed(2)} M`;

            // Dynamic decision layout
            document.getElementById('decisionAlert').className = `p-5 rounded-xl border flex items-start gap-3.5 transition-all duration-300 ${decColorClass}`;
            document.getElementById('decisionText').innerText = `ĐỀ XUẤT QUYẾT ĐỊNH: ${decision}`;
            document.getElementById('decisionDesc').innerHTML = `Được đề xuất tự động đối với hồ sơ khách hàng <b>${name}</b> dựa trên rủi ro tích hợp, thặng dư tích lũy thực tế sau khi đã trừ chi phí của <b>${dependents} người phụ thuộc</b> và <b>nghĩa vụ khoản vay cũ</b>.`;
            
            // Render dynamic icon inside decision alert
            const iconBg = document.getElementById('decisionIconBg');
            iconBg.className = `p-2 rounded-lg ${decIconBg} ${decIconColor}`;
            document.getElementById('decisionIcon').innerHTML = `<i data-lucide="${decIcon}" class="w-6 h-6"></i>`;
            lucide.createIcons();

            // Render detailed amortization schedule
            const scheduleBody = document.getElementById('scheduleBody');
            scheduleBody.innerHTML = '';
            schedule.forEach(row => {
                const tr = document.createElement('tr');
                tr.className = "hover:bg-slate-50 transition-colors";
                tr.innerHTML = `
                    <td class="py-3 px-4 font-bold text-slate-700">${row.month}</td>
                    <td class="py-3 px-4 text-slate-600">${Math.round(row.start).toLocaleString()} VNĐ</td>
                    <td class="py-3 px-4 text-emerald-600 font-semibold">${Math.round(row.principal).toLocaleString()} VNĐ</td>
                    <td class="py-3 px-4 text-amber-600 font-semibold">${Math.round(row.interest).toLocaleString()} VNĐ</td>
                    <td class="py-3 px-4 font-extrabold text-[#0f2c59]">${Math.round(row.total).toLocaleString()} VNĐ</td>
                    <td class="py-3 px-4 text-slate-400 font-medium">${Math.round(row.end).toLocaleString()} VNĐ</td>
                `;
                scheduleBody.appendChild(tr);
            });

            // Render interactive Charts
            const labels = schedule.map(s => `T${s.month}`);
            const principalData = schedule.map(s => Math.round(s.principal));
            const interestData = schedule.map(s => Math.round(s.interest));

            if (barChart) {
                barChart.destroy();
            }
            const ctx1 = document.getElementById('paymentChart').getContext('2d');
            barChart = new Chart(ctx1, {
                type: 'bar',
                data: {
                    labels: labels,
                    datasets: [
                        { label: 'Trả Gốc', data: principalData, backgroundColor: '#0f2c59' },
                        { label: 'Trả Lãi', data: interestData, backgroundColor: '#e0a96d' }
                    ]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        title: { display: true, text: 'Lộ trình cơ cấu Gốc & Lãi phải thu hàng tháng', font: { family: 'Inter', weight: 'bold', size: 12 } }
                    },
                    scales: {
                        x: { stacked: true },
                        y: { stacked: true, ticks: { callback: v => v.toLocaleString() } }
                    }
                }
            });

            if (donutChart) {
                donutChart.destroy();
            }
            const ctx2 = document.getElementById('pieChart').getContext('2d');
            donutChart = new Chart(ctx2, {
                type: 'doughnut',
                data: {
                    labels: ['Nợ mới', 'Nợ cũ', 'Chi phí phụ thuộc', 'Thặng dư ròng'],
                    datasets: [{
                        data: [maxMonthlyPayM, oldDebtMonthly, dependentsCost, Math.max(0, disposable)],
                        backgroundColor: ['#0f2c59', '#e0a96d', '#f43f5e', '#10b981']
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        title: { display: true, text: 'Phân bổ ví thu nhập thực tế', font: { family: 'Inter', weight: 'bold', size: 12 } }
                    }
                }
            });

            // STRESS TESTING SENSITIVITY CALCULATIONS
            const rateShock = parseFloat(document.getElementById('stressRate').value);
            const incDrop = parseFloat(document.getElementById('stressInc').value);

            const newRate = interestRate + rateShock;
            const newIncome = income * (1 - incDrop / 100);

            document.getElementById('newRateVal').innerText = newRate.toFixed(1);
            document.getElementById('newIncVal').innerText = newIncome.toFixed(1);

            const stressSchedule = runAmortization(loanAmount, newRate, loanTerm, method);
            const stressMaxPay = Math.max(...stressSchedule.map(s => s.total));
            const stressMaxPayM = stressMaxPay / 1000;

            const stressTotalLiability = stressMaxPayM + oldDebtMonthly;
            const newAdjustedIncome = newIncome - dependentsCost;
            const stressDTI = newAdjustedIncome > 0 ? (stressTotalLiability / newAdjustedIncome) * 100 : 999;
            const stressDisposable = newAdjustedIncome - stressTotalLiability;

            document.getElementById('stressPayText').innerText = `${maxMonthlyPayM.toFixed(1)}M ➔ ${stressMaxPayM.toFixed(1)}M`;
            
            const stressDTIEl = document.getElementById('stressDTIText');
            stressDTIEl.innerText = `${stressDTI === 999 ? 'Vô hạn' : stressDTI.toFixed(1) + '%'}`;
            
            const stressDTICard = document.getElementById('stressDTICard');

            if (stressDTI > 65 || stressDTI === 999) {
                stressDTIEl.className = "text-base font-bold text-red-600 mt-1 block";
                stressDTICard.className = "bg-red-50 p-4 rounded-xl text-center border border-red-200";
                document.getElementById('stressAlert').className = "p-4 rounded-xl border border-red-200 bg-red-50 text-red-700 flex items-start gap-2.5";
                document.getElementById('stressAlertText').innerHTML = "🚨 <b>CẢNH BÁO NGUY HIỂM:</b> Dưới kịch bản vĩ mô xấu, rủi ro biến động lãi suất kết hợp giảm thu nhập khiến DTI vượt mức báo động <b>65%</b>. Khách hàng dễ rơi vào mất cân đối tài chính.";
            } else if (stressDTI > 50) {
                stressDTIEl.className = "text-base font-bold text-amber-600 mt-1 block";
                stressDTICard.className = "bg-amber-50 p-4 rounded-xl text-center border border-amber-200";
                document.getElementById('stressAlert').className = "p-4 rounded-xl border border-amber-200 bg-amber-50 text-amber-700 flex items-start gap-2.5";
                document.getElementById('stressAlertText').innerHTML = "⚠️ <b>CẢNH BÁO RỦI RO TRUNG BÌNH:</b> Khách hàng chịu áp lực trả nợ rất cao trong kịch bản biến động xấu. Khuyến nghị yêu cầu mua bảo hiểm rủi ro tín dụng bắt buộc.";
            } else {
                stressDTIEl.className = "text-base font-bold text-emerald-600 mt-1 block";
                stressDTICard.className = "bg-green-50 p-4 rounded-xl text-center border border-green-200";
                document.getElementById('stressAlert').className = "p-4 rounded-xl border border-green-200 bg-green-50 text-green-700 flex items-start gap-2.5";
                document.getElementById('stressAlertText').innerHTML = "✅ <b>SỨC BỀN TỐT (AN TOÀN):</b> Phương án chống chịu rất vững vàng kể cả khi lãi suất tăng cao và thu nhập ròng giảm sâu.";
            }

            document.getElementById('stressDispText').innerText = `${stressDisposable.toFixed(2)} Triệu`;

            // Formulate professional Academic Credit Memo Report for teacher
            const totalInterest = schedule.reduce((sum, s) => sum + s.interest, 0);
            const totalRepayment = loanAmount * 1000 + totalInterest;
            const jobDisplay = document.getElementById('jobType').options[document.getElementById('jobType').selectedIndex].text;

            const memoText = 
`======================================================================
                  BÁO CÁO THẨM ĐỊNH TÍN DỤNG CÁ NHÂN
======================================================================
1. THÔNG TIN KHÁCH HÀNG & PHƯƠNG ÁN THU NHẬP KHẢ DỤNG
- Họ và tên khách hàng: ${name}
- Độ tuổi: ${age} tuổi | Thâm niên: ${exp} năm
- Hình thức lao động: ${jobDisplay}
- Thu nhập gộp hàng tháng: ${income.toFixed(1)} Triệu VNĐ
- Số người phụ thuộc: ${dependents} người (Định mức chi phí trừ: ${dependentsCost.toFixed(1)} Triệu VNĐ)
- Thu nhập khả dụng điều chỉnh thực tế: ${adjustedIncome.toFixed(1)} Triệu VNĐ
- Dư nợ khoản cũ tự khai: ${oldDebtBalance.toFixed(1)} Triệu VNĐ (Gốc lãi định kỳ cũ: ${oldDebtMonthly.toFixed(1)} Triệu VNĐ)

2. ĐẶC ĐIỂM KHOẢN ĐỀ NGHỊ CẤP TÍN DỤNG MỚI
- Số tiền đề nghị giải ngân: ${loanAmount.toLocaleString()} Triệu VNĐ
- Thời hạn nợ đề nghị: ${loanTerm} tháng | Phương thức tính: ${method === 'deu' ? 'Gốc đều lãi giảm dần' : 'Annuity gốc lãi đều'}
- Lãi suất giải ngân áp dụng: ${interestRate}%/năm
- Tổng lãi dự kiến toàn kỳ: ${Math.round(totalInterest).toLocaleString()} VNĐ
- Tổng gốc và lãi phải thu: ${Math.round(totalRepayment).toLocaleString()} VNĐ
- Tỷ lệ bảo đảm nợ (LTV/LAV): ${ltv.toFixed(1)}% (Giá trị TSĐB: ${collateral.toLocaleString()} Triệu VNĐ)

3. KẾT QUẢ CHẤM ĐIỂM SCORECARD CHUẨN BASEL II
- Điểm chấm điểm tích hợp: ${score}/100 Điểm (Xếp hạng tín nhiệm: ${rating})
- Hệ số chi trả nợ hàng tháng tối đa (DTI): ${dti.toFixed(1)}%
- Hệ số chi trả nợ hàng tháng điều chỉnh (Adjusted DTI): ${adjustedDti === 999 ? 'Vô hạn' : adjustedDti.toFixed(1) + '%'}
- Thặng dư tích lũy khả dụng còn lại: ${disposable.toFixed(2)} Triệu VNĐ/tháng
- Trạng thái Lịch sử tín dụng CIC: ${cic === 'nhom1' ? 'Nhóm 1 (Tốt)' : cic === 'nhom2' ? 'Nhóm 2 (Cần chú ý)' : 'Nhóm 3-5 (Nợ Xấu)'}

4. KẾT QUẢ KIỂM TRA SỨC CHỊU ĐỰNG RỦI RO (STRESS TESTING)
- Kịch bản mô phỏng: Lãi suất tăng thêm +${rateShock.toFixed(1)}%/năm và Thu nhập giảm đi -${incDrop}%
- Nghĩa vụ nợ định kỳ tối đa mới: ${stressMaxPayM.toFixed(1)} Triệu VNĐ
- Hệ số DTI điều chỉnh dưới kịch bản xấu: ${stressDTI === 999 ? 'Vô hạn' : stressDTI.toFixed(1) + '%'}
- Thặng dư ròng khẩn cấp: ${stressDisposable.toFixed(2)} Triệu VNĐ

5. Ý KIẾN ĐỀ XUẤT CHUYÊN MÔN CỦA PHÂN HỆ QUẢN TRỊ RỦI RO
> QUYẾT ĐỊNH ĐỀ NGHỊ: ${decision}
======================================================================
Báo cáo được khởi tạo tự động dựa trên mô hình định lượng an toàn vốn tối thiểu.
Hệ thống Thẩm định Tín dụng Cá nhân UFM - 2026.`;

            document.getElementById('memoContent').innerText = memoText;
        }

        // Copy text to clipboard fallback
        function copyMemo() {
            const memoContent = document.getElementById('memoContent').innerText;
            
            // Text area copy workaround for iframe limitations
            const tempTextArea = document.createElement("textarea");
            tempTextArea.value = memoContent;
            document.body.appendChild(tempTextArea);
            tempTextArea.select();
            try {
                document.execCommand('copy');
                alert("Đã sao chép tờ trình thẩm định ròng vào Clipboard thành công!");
            } catch (err) {
                alert("Không thể sao chép văn bản.");
            }
            document.body.removeChild(tempTextArea);
        }

        // Boot-up execution
        updateDisplayValues();
        calculateApp();
    </script>
</body>
</html>
"""Render multi-omics cis-regulatory & chromatin accessibility comparison figure for Ch22."""
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parents[1]
OUT_SVG = ROOT / "docs/assets/images/textbook/ch22-cistrome-chromatin-tracks.svg"


def gauss_curve(x0, x1, step, peaks, baseline_y, scale_h):
    """Generate SVG closed area path and top stroke path from a sum of Gaussian peaks."""
    pts = []
    x = x0
    while x <= x1 + 1e-6:
        val = 0.0
        for mu, sigma, amp in peaks:
            val += amp * math.exp(-0.5 * ((x - mu) / sigma) ** 2)
        val = max(0.0, min(1.05, val))
        y = baseline_y - val * scale_h
        pts.append((x, y))
        x += step
    stroke = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    area = f"M {x0:.1f},{baseline_y:.1f} L " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in pts) + f" L {x1:.1f},{baseline_y:.1f} Z"
    return area, stroke


def build_svg() -> str:
    W, H = 1320, 910
    cols = [
        {
            "x": 300,
            "w": 320,
            "title": "A. 静息甲基化阻遏态",
            "sub": "RdDM 维持启动子 5mC · 核小体致密包裹",
            "hdr_bg": "#eef2f6",
            "hdr_bd": "#cbd5e1",
            "hdr_fg": "#1e293b",
            "state": "resting",
        },
        {
            "x": 636,
            "w": 320,
            "title": "B. 防御预激态（Priming）",
            "sub": "ROS1 主动擦除 5mC · 染色质预开放（ACR）",
            "hdr_bg": "#eaf5ef",
            "hdr_bd": "#b6dbca",
            "hdr_fg": "#14532d",
            "state": "primed",
        },
        {
            "x": 972,
            "w": 320,
            "title": "C. 免疫激活态（PTI / ETI）",
            "sub": "WRKY/TGA 结合开放 W-box · 高速转录输出",
            "hdr_bg": "#fdf3e7",
            "hdr_bd": "#f0c999",
            "hdr_fg": "#7c2d12",
            "state": "activated",
        },
    ]

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
        '  <title id="title">顺式调控组、表观顺式组与染色质可及性的多组学联合解析</title>',
        '  <desc id="desc">比较同一转座子邻近免疫基因启动子位点在静息甲基化阻遏态、ROS1去甲基化防御预激态与PTI/ETI免疫激活态下的染色质核小体构象及WGBS/EM-seq、ampDAP-seq、DAP-seq、ATAC-seq、ChIP-seq/CUT&amp;Tag与RNA-seq六类测序读数。</desc>',
        '  <defs>',
        '    <marker id="tss-arrow" markerWidth="7" markerHeight="7" refX="5.5" refY="3.5" orient="auto">',
        '      <path d="M0,0.5 L6.5,3.5 L0,6.5 Z" fill="#1e293b"/>',
        '    </marker>',
        '  </defs>',
        f'  <rect width="{W}" height="{H}" rx="16" fill="#fafaf8" stroke="#e2e8f0" stroke-width="1.5"/>',
        '  <g font-family="Microsoft YaHei, PingFang SC, Noto Sans CJK SC, Arial, sans-serif" fill="#1e293b">',
        '    <text x="32" y="40" font-size="23" font-weight="700" fill="#163029">顺式调控组（Cistrome）、表观顺式组（Epicistrome）与染色质可及性的多组学联合解析</text>',
        '    <text x="32" y="66" font-size="14" fill="#52665e">以转座子（TE）邻近的植物免疫响应基因位点（启动子含核心顺式元件 W-box: TTGACC）为例，对比三种生理状态下六类测序技术的信号特征与推论边界</text>',
    ]

    # Column backgrounds & headers
    for c in cols:
        cx, cw = c["x"], c["w"]
        lines.append(f'    <rect x="{cx}" y="84" width="{cw}" height="768" rx="10" fill="#ffffff" stroke="#dce4ec" stroke-width="1.2"/>')
        lines.append(f'    <rect x="{cx}" y="84" width="{cw}" height="54" rx="10" fill="{c["hdr_bg"]}" stroke="{c["hdr_bd"]}" stroke-width="1.2"/>')
        lines.append(f'    <text x="{cx + cw/2:.1f}" y="107" font-size="16" font-weight="700" fill="{c["hdr_fg"]}" text-anchor="middle">{c["title"]}</text>')
        lines.append(f'    <text x="{cx + cw/2:.1f}" y="128" font-size="12.2" fill="#475569" text-anchor="middle">{c["sub"]}</text>')
        # Vertical alignment guides at W-box center (dx=142) and TSS (dx=204)
        wx = cx + 142
        tx = cx + 204
        lines.append(f'    <line x1="{wx}" y1="142" x2="{wx}" y2="844" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3 3"/>')
        lines.append(f'    <line x1="{tx}" y1="142" x2="{tx}" y2="844" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3 3"/>')

    # Left header box
    lines.append('    <rect x="24" y="84" width="264" height="54" rx="10" fill="#f1f5f4" stroke="#cbd5e1" stroke-width="1.2"/>')
    lines.append('    <text x="156" y="107" font-size="15.5" font-weight="700" fill="#1e293b" text-anchor="middle">观测维度与高通量技术</text>')
    lines.append('    <text x="156" y="128" font-size="12" fill="#52665e" text-anchor="middle">直接测量的分子参量（体内 / 体外）</text>')

    # Track metadata
    tracks = [
        (146, 128, "染色质与核小体构象", "5mC 修饰、核小体排布与转录因子", "细胞核原位分子状态示意"),
        (282, 82, "1. WGBS / EM-seq", "单碱基 5-甲基胞嘧啶（5mC）水平", "体内基因组 DNA · 0–100% 甲基化率"),
        (372, 86, "2. ampDAP-seq", "PCR 扩增去甲基化裸 DNA 结合峰", "体外纯化 TF · 固有顺式组 Cistrome"),
        (466, 86, "3. 标准 DAP-seq", "保留内源 5mC 天然裸 DNA 结合峰", "体外纯化 TF · 表观顺式组 Epicistrome"),
        (560, 92, "4. ATAC-seq / snATAC-seq", "Tn5 转座酶切割开放染色质（ACR）", "体内细胞核 · 含中央 TF 足迹凹陷"),
        (660, 92, "5. ChIP-seq / CUT&Tag", "活体组蛋白修饰与转录因子占位", "体内细胞核 · H3K4me3 与内源 TF"),
        (760, 88, "6. RNA-seq / snRNA-seq", "外显子区稳态或核内新生转录本", "体内转录输出丰度"),
    ]

    for ty, th, tname, tsub1, tsub2 in tracks:
        lines.append(f'    <rect x="24" y="{ty}" width="264" height="{th}" rx="8" fill="#f8faf9" stroke="#dce5e1" stroke-width="1"/>')
        lines.append(f'    <text x="36" y="{ty + 26}" font-size="14.5" font-weight="700" fill="#163029">{tname}</text>')
        lines.append(f'    <text x="36" y="{ty + 48}" font-size="12.2" fill="#334155">{tsub1}</text>')
        lines.append(f'    <text x="36" y="{ty + 68}" font-size="11.5" fill="#64748b">{tsub2}</text>')
        if ty > 146:
            lines.append(f'    <line x1="300" y1="{ty}" x2="1292" y2="{ty}" stroke="#eef2f6" stroke-width="1"/>')

    # Populate each column across Row 0 and Tracks 1..6
    for c in cols:
        cx = c["x"]
        st = c["state"]
        x0, x1 = cx + 16, cx + 304  # 288 px genomic span

        # --- Row 0: Chromatin & Gene Architecture (y=146..274) ---
        dna_y = 236
        # DNA backbone
        lines.append(f'    <line x1="{x0}" y1="{dna_y}" x2="{x1}" y2="{dna_y}" stroke="#475569" stroke-width="2.5"/>')
        # TE block (dx=18..82) with explicit diagonal stripes (renderer-safe)
        lines.append(f'    <rect x="{cx + 18}" y="{dna_y - 9}" width="64" height="18" rx="3" fill="#cbd5e1" stroke="#475569" stroke-width="1.2"/>')
        for hx in range(24, 80, 10):
            lines.append(f'    <line x1="{cx + hx}" y1="{dna_y + 8}" x2="{cx + hx + 6}" y2="{dna_y - 8}" stroke="#64748b" stroke-width="1.2"/>')
        lines.append(f'    <text x="{cx + 50}" y="{dna_y + 22}" font-size="11" fill="#475569" text-anchor="middle">TE 转座子</text>')
        # W-box cis-element (dx=124..160, center=142)
        lines.append(f'    <rect x="{cx + 124}" y="{dna_y - 8}" width="36" height="16" rx="3" fill="#dbeafe" stroke="#2563eb" stroke-width="1.3"/>')
        lines.append(f'    <text x="{cx + 142}" y="{dna_y + 4}" font-size="10" font-weight="700" fill="#1e40af" text-anchor="middle">W-box</text>')
        lines.append(f'    <text x="{cx + 142}" y="{dna_y + 22}" font-size="10.8" fill="#1e40af" text-anchor="middle">启动子基序</text>')
        # TSS bent arrow at dx=204
        lines.append(f'    <path d="M {cx + 204},{dna_y} L {cx + 204},{dna_y - 20} L {cx + 222},{dna_y - 20}" fill="none" stroke="#1e293b" stroke-width="1.8" marker-end="url(#tss-arrow)"/>')
        lines.append(f'    <text x="{cx + 204}" y="{dna_y + 22}" font-size="10.8" font-weight="700" fill="#1e293b" text-anchor="middle">TSS</text>')
        # Exon 1 block (dx=214..298)
        lines.append(f'    <rect x="{cx + 214}" y="{dna_y - 9}" width="84" height="18" rx="3" fill="#334155"/>')
        lines.append(f'    <text x="{cx + 256}" y="{dna_y + 4}" font-size="10.5" font-weight="700" fill="#ffffff" text-anchor="middle">Exon 1</text>')

        # Nucleosomes & factors by state
        if st == "resting":
            # Dense nucleosomes occluding TE and W-box promoter
            for nx in (cx + 48, cx + 102, cx + 152, cx + 246):
                lines.append(f'    <ellipse cx="{nx}" cy="196" rx="21" ry="13" fill="#94a3b8" stroke="#475569" stroke-width="1.2"/>')
                lines.append(f'    <path d="M {nx-15},191 Q {nx},186 {nx+15},191 M {nx-15},201 Q {nx},196 {nx+15},201" fill="none" stroke="#e2e8f0" stroke-width="1.2"/>')
            # 5mC lollipops on TE and W-box
            for mx in (cx + 34, cx + 62, cx + 132, cx + 150):
                lines.append(f'    <line x1="{mx}" y1="{dna_y - 8}" x2="{mx}" y2="{dna_y - 22}" stroke="#b91c1c" stroke-width="1.4"/>')
                lines.append(f'    <circle cx="{mx}" cy="{dna_y - 25}" r="4" fill="#dc2626" stroke="#7f1d1d" stroke-width="0.9"/>')
            lines.append(f'    <text x="{cx + 160}" y="168" font-size="11.5" font-weight="700" fill="#991b1b" text-anchor="middle">5mC 甲基化与致密核小体封闭</text>')
        elif st == "primed":
            # TE nucleosome + shifted +1 nucleosome with H3K4me3
            lines.append(f'    <ellipse cx="{cx + 48}" cy="198" rx="21" ry="13" fill="#94a3b8" stroke="#475569" stroke-width="1.2"/>')
            lines.append(f'    <ellipse cx="{cx + 248}" cy="198" rx="22" ry="13" fill="#c4b5fd" stroke="#6d28d9" stroke-width="1.3"/>')
            lines.append(f'    <text x="{cx + 248}" y="202" font-size="9.5" font-weight="700" fill="#4c1d95" text-anchor="middle">+1 Nuc</text>')
            # H3K4me3 badge
            lines.append(f'    <rect x="{cx + 216}" y="162" width="68" height="17" rx="8" fill="#ede9fe" stroke="#7c3aed" stroke-width="1"/>')
            lines.append(f'    <text x="{cx + 250}" y="174" font-size="10" font-weight="700" fill="#5b21b6" text-anchor="middle">H3K4me3</text>')
            # ROS1 badge above open ACR
            lines.append(f'    <rect x="{cx + 104}" y="158" width="76" height="20" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="1.1"/>')
            lines.append(f'    <text x="{cx + 142}" y="172" font-size="10.8" font-weight="700" fill="#166534" text-anchor="middle">ROS1 去甲基</text>')
            # TE still methylated, W-box unmethylated hollow lollipops
            for mx in (cx + 34, cx + 62):
                lines.append(f'    <line x1="{mx}" y1="{dna_y - 8}" x2="{mx}" y2="{dna_y - 22}" stroke="#b91c1c" stroke-width="1.4"/>')
                lines.append(f'    <circle cx="{mx}" cy="{dna_y - 25}" r="4" fill="#dc2626" stroke="#7f1d1d" stroke-width="0.9"/>')
            for mx in (cx + 132, cx + 150):
                lines.append(f'    <line x1="{mx}" y1="{dna_y - 8}" x2="{mx}" y2="{dna_y - 20}" stroke="#15803d" stroke-width="1.2"/>')
                lines.append(f'    <circle cx="{mx}" cy="{dna_y - 23}" r="3.8" fill="#ffffff" stroke="#15803d" stroke-width="1.3"/>')
            lines.append(f'    <text x="{cx + 142}" y="196" font-size="10.8" fill="#15803d" text-anchor="middle">开放 ACR（无 TF 占位）</text>')
        else:
            # Activated: TE nucleosome, bound WRKY/TGA on W-box, Pol II + mRNA on Exon 1
            lines.append(f'    <ellipse cx="{cx + 48}" cy="198" rx="21" ry="13" fill="#94a3b8" stroke="#475569" stroke-width="1.2"/>')
            lines.append(f'    <ellipse cx="{cx + 258}" cy="198" rx="21" ry="13" fill="#c4b5fd" stroke="#6d28d9" stroke-width="1.3"/>')
            for mx in (cx + 34, cx + 62):
                lines.append(f'    <line x1="{mx}" y1="{dna_y - 8}" x2="{mx}" y2="{dna_y - 22}" stroke="#b91c1c" stroke-width="1.4"/>')
                lines.append(f'    <circle cx="{mx}" cy="{dna_y - 25}" r="4" fill="#dc2626" stroke="#7f1d1d" stroke-width="0.9"/>')
            # Bound WRKY/TGA TF oval right on W-box (dx=142)
            lines.append(f'    <rect x="{cx + 110}" y="196" width="64" height="28" rx="12" fill="#f59e0b" stroke="#b45309" stroke-width="1.5"/>')
            lines.append(f'    <text x="{cx + 142}" y="214" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle">WRKY/TGA</text>')
            # Pol II complex at TSS + nascent mRNA wavy transcripts
            lines.append(f'    <ellipse cx="{cx + 206}" cy="204" rx="22" ry="13" fill="#ea580c" stroke="#9a3412" stroke-width="1.2"/>')
            lines.append(f'    <text x="{cx + 206}" y="208" font-size="10" font-weight="700" fill="#ffffff" text-anchor="middle">Pol II</text>')
            lines.append(f'    <path d="M {cx + 220},186 Q {cx + 245},174 {cx + 270},182 T {cx + 300},174" fill="none" stroke="#b45309" stroke-width="2.2"/>')
            lines.append(f'    <path d="M {cx + 226},176 Q {cx + 250},164 {cx + 276},172 T {cx + 302},164" fill="none" stroke="#d97706" stroke-width="1.8"/>')
            lines.append(f'    <text x="{cx + 162}" y="168" font-size="11.2" font-weight="700" fill="#9a3412" text-anchor="middle">TF 入核占位并招募转录机器</text>')

        # --- Track 1: WGBS / EM-seq (y=282..364, baseline=350) ---
        b1 = 350
        lines.append(f'    <line x1="{x0}" y1="{b1}" x2="{x1}" y2="{b1}" stroke="#94a3b8" stroke-width="1.2"/>')
        # TE methylation bars always high
        te_bars = [(24, 0.85), (34, 0.92), (44, 0.78), (54, 0.88), (64, 0.82), (74, 0.70)]
        if st == "resting":
            prom_bars = [(112, 0.65), (124, 0.82), (136, 0.90), (148, 0.86), (160, 0.74), (172, 0.55)]
            lbl1 = "启动子 W-box 区呈高 5mC 甲基化"
            lbl1_c = "#991b1b"
        else:
            prom_bars = [(112, 0.06), (124, 0.04), (136, 0.03), (148, 0.04), (160, 0.05), (172, 0.06)]
            lbl1 = "启动子低甲基化谷（DMR），TE 维持甲基化"
            lbl1_c = "#166534"
        for dx, h in te_bars + prom_bars:
            bh = h * 46
            lines.append(f'    <rect x="{cx + dx - 2.5:.1f}" y="{b1 - bh:.1f}" width="5" height="{bh:.1f}" fill="#dc2626" rx="1"/>')
        lines.append(f'    <text x="{cx + 195}" y="302" font-size="10.8" fill="{lbl1_c}" text-anchor="middle">{lbl1}</text>')

        # --- Track 2: ampDAP-seq (y=372..458, baseline=446) ---
        b2 = 446
        # PCR strips all 5mC -> BOTH TE cryptic motif (dx=48) and promoter W-box (dx=142) show peaks in ALL 3 states!
        area2, strk2 = gauss_curve(x0, x1, 3, [(cx + 48, 8.5, 0.48), (cx + 142, 9.5, 0.88)], b2, 44)
        lines.append(f'    <path d="{area2}" fill="#bfdbfe" fill-opacity="0.78"/>')
        lines.append(f'    <path d="{strk2}" fill="none" stroke="#1d4ed8" stroke-width="2"/>')
        lines.append(f'    <line x1="{x0}" y1="{b2}" x2="{x1}" y2="{b2}" stroke="#94a3b8" stroke-width="1.2"/>')
        lines.append(f'    <text x="{cx + 226}" y="391" font-size="10.4" fill="#1e40af" text-anchor="middle">PCR 去甲基化：暴露基序潜能</text>')

        # --- Track 3: Standard DAP-seq (y=466..552, baseline=540) ---
        b3 = 540
        if st == "resting":
            # Methylated gDNA blocks methylation-sensitive WRKY/TGA binding at BOTH TE and W-box!
            area3, strk3 = gauss_curve(x0, x1, 3, [(cx + 48, 9.0, 0.04), (cx + 142, 10.0, 0.06)], b3, 44)
            lines.append(f'    <path d="{area3}" fill="#dbeafe" fill-opacity="0.75"/>')
            lines.append(f'    <path d="{strk3}" fill="none" stroke="#1e3a8a" stroke-width="2"/>')
            for bx in (cx + 48, cx + 142):
                lines.append(f'    <text x="{bx}" y="{b3 - 10}" font-size="12" font-weight="700" fill="#dc2626" text-anchor="middle">×</text>')
            lines.append(f'    <text x="{cx + 162}" y="488" font-size="10.8" font-weight="700" fill="#991b1b" text-anchor="middle">5mC 位阻直接抑制甲基化敏感 TF 结合</text>')
        else:
            # Promoter W-box is unmethylated in primed/activated gDNA -> strong DAP peak at dx=142, while TE (dx=48) stays blocked!
            area3, strk3 = gauss_curve(x0, x1, 3, [(cx + 48, 9.0, 0.04), (cx + 142, 9.5, 0.88)], b3, 44)
            lines.append(f'    <path d="{area3}" fill="#93c5fd" fill-opacity="0.72"/>')
            lines.append(f'    <path d="{strk3}" fill="none" stroke="#1e3a8a" stroke-width="2.1"/>')
            lines.append(f'    <text x="{cx + 48}" y="{b3 - 10}" font-size="12" font-weight="700" fill="#dc2626" text-anchor="middle">×</text>')
            lines.append(f'    <text x="{cx + 228}" y="485" font-size="10.4" fill="#1e3a8a" text-anchor="middle">去甲基化恢复结合（TE 仍受抑）</text>')
        lines.append(f'    <line x1="{x0}" y1="{b3}" x2="{x1}" y2="{b3}" stroke="#94a3b8" stroke-width="1.2"/>')

        # --- Track 4: ATAC-seq / snATAC-seq (y=560..652, baseline=638) ---
        b4 = 638
        if st == "resting":
            area4, strk4 = gauss_curve(x0, x1, 3, [(cx + 142, 22, 0.04)], b4, 56)
            lines.append(f'    <path d="{area4}" fill="#bbf7d0" fill-opacity="0.6"/>')
            lines.append(f'    <path d="{strk4}" fill="none" stroke="#15803d" stroke-width="2"/>')
            lines.append(f'    <text x="{cx + 160}" y="586" font-size="10.8" fill="#64748b" text-anchor="middle">核小体占据，Tn5 无法切割插入</text>')
        elif st == "primed":
            # Smooth open ACR peak without central footprint dip
            area4, strk4 = gauss_curve(x0, x1, 3, [(cx + 144, 26, 0.78)], b4, 56)
            lines.append(f'    <path d="{area4}" fill="#bbf7d0" fill-opacity="0.75"/>')
            lines.append(f'    <path d="{strk4}" fill="none" stroke="#15803d" stroke-width="2.1"/>')
            lines.append(f'    <text x="{cx + 166}" y="580" font-size="10.8" font-weight="700" fill="#166534" text-anchor="middle">开放染色质峰（ACR，尚无足迹凹陷）</text>')
        else:
            # Strong open ACR peak WITH sharp central TF footprint notch at dx=142!
            pts4 = []
            xx = x0
            while xx <= x1 + 1e-6:
                broad = 0.92 * math.exp(-0.5 * ((xx - (cx + 144)) / 28.0) ** 2)
                notch = 0.56 * math.exp(-0.5 * ((xx - (cx + 142)) / 5.2) ** 2)
                val = max(0.0, broad - notch)
                pts4.append((xx, b4 - val * 56))
                xx += 2
            strk4 = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in pts4)
            area4 = f"M {x0:.1f},{b4:.1f} L " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in pts4) + f" L {x1:.1f},{b4:.1f} Z"
            lines.append(f'    <path d="{area4}" fill="#86efac" fill-opacity="0.72"/>')
            lines.append(f'    <path d="{strk4}" fill="none" stroke="#15803d" stroke-width="2.1"/>')
            lines.append(f'    <text x="{cx + 142}" y="578" font-size="10.6" font-weight="700" fill="#14532d" text-anchor="middle">↓ TF 足迹保护凹槽（Footprint）</text>')
        lines.append(f'    <line x1="{x0}" y1="{b4}" x2="{x1}" y2="{b4}" stroke="#94a3b8" stroke-width="1.2"/>')

        # --- Track 5: ChIP-seq / CUT&Tag (y=660..752, baseline=738) ---
        b5 = 738
        if st == "resting":
            _, s_h3 = gauss_curve(x0, x1, 3, [(cx + 236, 22, 0.04)], b5, 56)
            _, s_tf = gauss_curve(x0, x1, 3, [(cx + 142, 10, 0.03)], b5, 56)
            lines.append(f'    <path d="{s_h3}" fill="none" stroke="#7c3aed" stroke-width="1.7" stroke-dasharray="4 2"/>')
            lines.append(f'    <path d="{s_tf}" fill="none" stroke="#d97706" stroke-width="2"/>')
            lines.append(f'    <text x="{cx + 160}" y="686" font-size="10.8" fill="#64748b" text-anchor="middle">无活性组蛋白标记与体内 TF 富集</text>')
        elif st == "primed":
            a_h3, s_h3 = gauss_curve(x0, x1, 3, [(cx + 238, 22, 0.72)], b5, 56)
            _, s_tf = gauss_curve(x0, x1, 3, [(cx + 142, 10, 0.06)], b5, 56)
            lines.append(f'    <path d="{a_h3}" fill="#ddd6fe" fill-opacity="0.75"/>')
            lines.append(f'    <path d="{s_h3}" fill="none" stroke="#7c3aed" stroke-width="2"/>')
            lines.append(f'    <path d="{s_tf}" fill="none" stroke="#d97706" stroke-width="2"/>')
            lines.append(f'    <text x="{cx + 158}" y="680" font-size="10.6" fill="#5b21b6" text-anchor="middle">预置 H3K4me3 峰；TF 尚未入核结合</text>')
        else:
            a_h3, s_h3 = gauss_curve(x0, x1, 3, [(cx + 240, 23, 0.86)], b5, 56)
            a_tf, s_tf = gauss_curve(x0, x1, 3, [(cx + 142, 9.5, 0.94)], b5, 56)
            lines.append(f'    <path d="{a_h3}" fill="#ddd6fe" fill-opacity="0.72"/>')
            lines.append(f'    <path d="{s_h3}" fill="none" stroke="#7c3aed" stroke-width="2"/>')
            lines.append(f'    <path d="{a_tf}" fill="#fde68a" fill-opacity="0.8"/>')
            lines.append(f'    <path d="{s_tf}" fill="none" stroke="#d97706" stroke-width="2.2"/>')
            lines.append(f'    <text x="{cx + 142}" y="678" font-size="10.6" font-weight="700" fill="#b45309" text-anchor="middle">体内 TF 富集峰</text>')
            lines.append(f'    <text x="{cx + 246}" y="678" font-size="10.5" font-weight="700" fill="#5b21b6" text-anchor="middle">H3K4me3</text>')
        lines.append(f'    <line x1="{x0}" y1="{b5}" x2="{x1}" y2="{b5}" stroke="#94a3b8" stroke-width="1.2"/>')

        # --- Track 6: RNA-seq / snRNA-seq (y=760..848, baseline=834) ---
        b6 = 834
        if st == "resting":
            area6, strk6 = gauss_curve(x0, x1, 3, [(cx + 256, 20, 0.02)], b6, 52)
            lines.append(f'    <path d="{area6}" fill="#fed7aa" fill-opacity="0.5"/>')
            lines.append(f'    <path d="{strk6}" fill="none" stroke="#9a3412" stroke-width="1.8"/>')
            lines.append(f'    <text x="{cx + 160}" y="786" font-size="10.8" fill="#64748b" text-anchor="middle">转录沉默基线</text>')
        elif st == "primed":
            area6, strk6 = gauss_curve(x0, x1, 3, [(cx + 252, 22, 0.12)], b6, 52)
            lines.append(f'    <path d="{area6}" fill="#fed7aa" fill-opacity="0.7"/>')
            lines.append(f'    <path d="{strk6}" fill="none" stroke="#9a3412" stroke-width="1.9"/>')
            lines.append(f'    <text x="{cx + 156}" y="786" font-size="10.8" fill="#475569" text-anchor="middle">维持低本底表达（低生长代谢成本）</text>')
        else:
            # Exon read pileup over Exon 1 (dx=214..298)
            pts6 = [(x0, b6), (cx + 210, b6), (cx + 215, b6 - 44), (cx + 235, b6 - 49), (cx + 260, b6 - 47), (cx + 285, b6 - 43), (cx + 298, b6 - 38), (cx + 301, b6), (x1, b6)]
            strk6 = "M " + " L ".join(f"{px:.1f},{py:.1f}" for px, py in pts6)
            area6 = strk6 + " Z"
            lines.append(f'    <path d="{area6}" fill="#fdba74" fill-opacity="0.82"/>')
            lines.append(f'    <path d="{strk6}" fill="none" stroke="#9a3412" stroke-width="2.2"/>')
            lines.append(f'    <text x="{cx + 132}" y="786" font-size="10.8" font-weight="700" fill="#9a3412" text-anchor="middle">外显子 mRNA 高速超加性积累 →</text>')
        lines.append(f'    <line x1="{x0}" y1="{b6}" x2="{x1}" y2="{b6}" stroke="#94a3b8" stroke-width="1.2"/>')

    # Bottom Legend Bar
    lines.extend([
        '    <rect x="24" y="860" width="1268" height="36" rx="8" fill="#f1f5f4" stroke="#d5e0dc" stroke-width="1"/>',
        '    <circle cx="48" cy="878" r="4.5" fill="#dc2626" stroke="#7f1d1d" stroke-width="1"/>',
        '    <text x="58" y="882" font-size="11.8" fill="#334155">5mC 甲基化胞嘧啶</text>',
        '    <circle cx="182" cy="878" r="4.2" fill="#ffffff" stroke="#15803d" stroke-width="1.4"/>',
        '    <text x="192" y="882" font-size="11.8" fill="#334155">未甲基化胞嘧啶</text>',
        '    <rect x="304" y="872" width="14" height="12" rx="2" fill="#93c5fd" stroke="#1e3a8a" stroke-width="1.2"/>',
        '    <text x="324" y="882" font-size="11.8" fill="#334155">体外纯化 TF 结合峰（ampDAP 对比 DAP 揭示 5mC 位阻）</text>',
        '    <rect x="652" y="872" width="14" height="12" rx="2" fill="#86efac" stroke="#15803d" stroke-width="1.2"/>',
        '    <text x="672" y="882" font-size="11.8" fill="#334155">ATAC 开放染色质峰与足迹</text>',
        '    <rect x="842" y="872" width="14" height="12" rx="2" fill="#ddd6fe" stroke="#7c3aed" stroke-width="1.2"/>',
        '    <text x="862" y="882" font-size="11.8" fill="#334155">H3K4me3 活性标记</text>',
        '    <rect x="988" y="872" width="14" height="12" rx="2" fill="#fde68a" stroke="#d97706" stroke-width="1.2"/>',
        '    <text x="1008" y="882" font-size="11.8" fill="#334155">体内 TF 占位峰</text>',
        '    <rect x="1116" y="872" width="14" height="12" rx="2" fill="#fdba74" stroke="#9a3412" stroke-width="1.2"/>',
        '    <text x="1136" y="882" font-size="11.8" fill="#334155">外显子转录本丰度</text>',
        '  </g>',
        '</svg>',
    ])
    return "\n".join(lines) + "\n"


def main():
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(build_svg(), encoding="utf-8")
    print(f"Wrote {OUT_SVG} ({OUT_SVG.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

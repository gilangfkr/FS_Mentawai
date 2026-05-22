import json
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "mentawai_demand_clusters_by_island.json"
OUT_PATH = ROOT / "Mentawai_Demand_Cluster_Report.pdf"


def p(text, style):
    return Paragraph(str(text), style)


def fmt(value):
    if isinstance(value, float):
        return f"{value:.2f}".replace(".", ",")
    return str(value)


def range_fmt(values):
    return f"{fmt(values[0])}-{fmt(values[1])}"


def page_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#5A6573"))
    canvas.drawString(2 * cm, 1.25 * cm, "PLTS Mentawai - Laporan Demand Cluster")
    canvas.drawRightString(A4[0] - 2 * cm, 1.25 * cm, f"Page {doc.page}")
    canvas.restoreState()


def make_doc():
    frame = Frame(2 * cm, 2 * cm, A4[0] - 4 * cm, A4[1] - 4 * cm, id="normal")
    doc = BaseDocTemplate(
        str(OUT_PATH),
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2 * cm,
        title="Laporan Demand Cluster Mentawai",
        author="Codex Research Assistant",
    )
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=page_footer)])
    return doc


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "ReportTitle",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=22,
            leading=27,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#12324A"),
            spaceAfter=10,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=10,
            leading=14,
            alignment=TA_CENTER,
            textColor=colors.HexColor("#4B5563"),
            spaceAfter=18,
        ),
        "h1": ParagraphStyle(
            "H1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=19,
            textColor=colors.HexColor("#12324A"),
            spaceBefore=10,
            spaceAfter=7,
        ),
        "h2": ParagraphStyle(
            "H2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=11,
            leading=14,
            textColor=colors.HexColor("#1D4E6D"),
            spaceBefore=8,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=9.2,
            leading=13,
            textColor=colors.HexColor("#1F2933"),
            alignment=TA_LEFT,
            spaceAfter=6,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=7.5,
            leading=9.5,
            textColor=colors.HexColor("#1F2933"),
        ),
        "table_header": ParagraphStyle(
            "TableHeader",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=7.5,
            leading=9,
            textColor=colors.white,
            alignment=TA_CENTER,
        ),
        "table_cell": ParagraphStyle(
            "TableCell",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=7.3,
            leading=9,
            textColor=colors.HexColor("#1F2933"),
        ),
    }


def styled_table(data, widths, repeat_rows=1):
    table = Table(data, colWidths=widths, repeatRows=repeat_rows, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12324A")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, 0), 7.5),
                ("ALIGN", (0, 0), (-1, 0), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#CBD5E1")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F6F9FC")]),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return table


def build():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    s = styles()
    story = []

    story.append(p("Laporan Demand Listrik Terstruktur", s["title"]))
    story.append(
        p(
            "PLTS 50 MWp Kepulauan Mentawai | Household, Industry, Motor Tempel, dan Cold Chain per Pulau | 22 Mei 2026",
            s["subtitle"],
        )
    )

    story.append(p("Executive Summary", s["h1"]))
    story.append(
        p(
            "Laporan ini mengubah analisa evidence-based sebelumnya menjadi pemetaan demand listrik terstruktur untuk empat klaster pulau utama Mentawai: Siberut, Sipora, Pagai Utara, dan Pagai Selatan. Demand dikelompokkan ke dalam empat cluster investor-facing: Household, Industry, Potential Elektrifikasi Nelayan Motor Tempel, dan Potensi Elektrifikasi Cold Chain.",
            s["body"],
        )
    )
    total = data["system_total"]
    story.append(
        p(
            f"Total demand core scenario adalah {range_fmt(total['total_gwh_range'])} GWh/tahun. Kontribusi cluster Household sebesar {fmt(total['household_gwh'])} GWh/tahun, Industry {fmt(total['industry_gwh'])} GWh/tahun, elektrifikasi motor tempel {range_fmt(total['motor_tempel_electrification_gwh_range'])} GWh/tahun, dan cold-chain {range_fmt(total['cold_chain_electrification_gwh_range'])} GWh/tahun.",
            s["body"],
        )
    )
    story.append(
        p(
            "Batasan penting: angka ini adalah core scenario motor tempel dengan basis 1.822 unit mesin tempel. Jika long-tail dan kapal <5 GT ikut dielektrifikasi, demand nelayan naik ke expanded-fleet scenario dari analisa sebelumnya.",
            s["body"],
        )
    )

    story.append(p("Demand per Pulau dan Cluster", s["h1"]))
    cluster_rows = [
        [
            p("Pulau", s["table_header"]),
            p("Household", s["table_header"]),
            p("Industry", s["table_header"]),
            p("Motor Tempel", s["table_header"]),
            p("Cold Chain", s["table_header"]),
            p("Total", s["table_header"]),
        ]
    ]
    for row in data["demand_by_island_and_cluster"]:
        cluster_rows.append(
            [
                p(row["island"], s["table_cell"]),
                p(fmt(row["household_gwh"]), s["table_cell"]),
                p(fmt(row["industry_gwh"]), s["table_cell"]),
                p(range_fmt(row["motor_tempel_electrification_gwh_range"]), s["table_cell"]),
                p(range_fmt(row["cold_chain_electrification_gwh_range"]), s["table_cell"]),
                p(range_fmt(row["total_gwh_range"]), s["table_cell"]),
            ]
        )
    cluster_rows.append(
        [
            p("TOTAL", s["table_cell"]),
            p(fmt(total["household_gwh"]), s["table_cell"]),
            p(fmt(total["industry_gwh"]), s["table_cell"]),
            p(range_fmt(total["motor_tempel_electrification_gwh_range"]), s["table_cell"]),
            p(range_fmt(total["cold_chain_electrification_gwh_range"]), s["table_cell"]),
            p(range_fmt(total["total_gwh_range"]), s["table_cell"]),
        ]
    )
    story.append(styled_table(cluster_rows, [2.9 * cm, 2.4 * cm, 2.4 * cm, 3 * cm, 2.7 * cm, 2.8 * cm]))
    story.append(Spacer(1, 0.35 * cm))
    story.append(p("Satuan: GWh/tahun. Angka range menunjukkan ketidakpastian skenario.", s["small"]))

    story.append(p("Logika Cluster", s["h1"]))
    logic_rows = [[p("Cluster", s["table_header"]), p("Definisi dan Metode", s["table_header"])]]
    for item in data["cluster_definitions"]:
        logic_rows.append(
            [
                p(item["cluster"], s["table_cell"]),
                p(f"{item['definition']} Metode: {item['method']}", s["table_cell"]),
            ]
        )
    story.append(styled_table(logic_rows, [4.5 * cm, 11.7 * cm]))

    story.append(PageBreak())
    story.append(p("Interpretasi per Pulau", s["h1"]))
    interpretations = {
        "Siberut": "Demand gabungan terbesar dalam core scenario. Demand household tinggi karena populasi dan kebutuhan elektrifikasi; output perikanan juga menjadikan Siberut kandidat kuat untuk beberapa node productive-use.",
        "Sipora": "Proxy beban PLN eksisting paling besar dan profil administrasi/wisata paling kuat. Cocok menjadi demonstrator awal untuk smart microgrid, BESS, dan operasi yang terlihat oleh investor.",
        "Pagai Utara": "Termasuk Sikakap dalam alokasi model ini. Relevansi perikanan dan logistik kuat, sehingga cocok untuk charging, mesin es, cold storage, dan layanan pelabuhan.",
        "Pagai Selatan": "Basis demand lebih kecil tetapi penting untuk pemerataan akses energi dan resilience. Cocok untuk PLTS modular tingkat desa dan productive-use node yang terarah.",
    }
    interp_rows = [[p("Pulau", s["table_header"]), p("Interpretasi", s["table_header"])]]
    for island, text in interpretations.items():
        interp_rows.append([p(island, s["table_cell"]), p(text, s["table_cell"])])
    story.append(styled_table(interp_rows, [3.2 * cm, 13 * cm]))

    story.append(p("Evidence Inventory untuk Traceability", s["h1"]))
    story.append(
        p(
            "Setiap angka demand mengacu pada evidence ID di bawah ini. Jenis evidence membedakan statistik resmi, asumsi kajian internal, dokumen perencanaan daerah, dan referensi teknis.",
            s["body"],
        )
    )
    evidence_rows = [
        [
            p("ID", s["table_header"]),
            p("Type", s["table_header"]),
            p("Sumber / Key Values", s["table_header"]),
            p("Dipakai untuk", s["table_header"]),
            p("Confidence", s["table_header"]),
        ]
    ]
    for ev in data["evidence_inventory"]:
        key_values = ev["source"] + "<br/>" + ev["key_values"]
        if ev.get("caveat"):
            key_values += "<br/>Caveat: " + ev["caveat"]
        evidence_rows.append(
            [
                p(ev["evidence_id"], s["table_cell"]),
                p(ev["type"], s["table_cell"]),
                p(key_values, s["table_cell"]),
                p(ev["used_for"], s["table_cell"]),
                p(ev["confidence"], s["table_cell"]),
            ]
        )
    story.append(styled_table(evidence_rows, [1.4 * cm, 2.6 * cm, 6.2 * cm, 4.2 * cm, 1.8 * cm]))

    story.append(PageBreak())
    story.append(p("Catatan Traceability", s["h1"]))
    story.append(p("Alokasi kecamatan ke pulau", s["h2"]))
    alloc_rows = [[p("Kecamatan", s["table_header"]), p("Pulau Alokasi", s["table_header"]), p("Catatan", s["table_header"])]]
    for item in data["district_to_island_allocation"]:
        alloc_rows.append(
            [
                p(item["district"], s["table_cell"]),
                p(item["island"], s["table_cell"]),
                p(item.get("note", ""), s["table_cell"]),
            ]
        )
    story.append(styled_table(alloc_rows, [5.2 * cm, 4.2 * cm, 6.8 * cm]))

    story.append(p("Caveats dan Kebutuhan Validasi", s["h1"]))
    caveat_rows = [[p("No.", s["table_header"]), p("Caveat / Kebutuhan Validasi", s["table_header"])]]
    for i, caveat in enumerate(data["caveats"], 1):
        caveat_rows.append([p(str(i), s["table_cell"]), p(caveat, s["table_cell"])])
    story.append(styled_table(caveat_rows, [1.3 * cm, 14.9 * cm]))

    story.append(p("Primary Source Links", s["h1"]))
    source_rows = [[p("Evidence ID", s["table_header"]), p("URL / Lokasi", s["table_header"])]]
    for ev in data["evidence_inventory"]:
        source_rows.append([p(ev["evidence_id"], s["table_cell"]), p(ev["url"], s["table_cell"])])
    story.append(styled_table(source_rows, [2.2 * cm, 14 * cm]))

    doc = make_doc()
    doc.build(story)


if __name__ == "__main__":
    build()
    print(OUT_PATH)

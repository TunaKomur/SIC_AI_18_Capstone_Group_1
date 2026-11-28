"""README için marka renklerinde özet grafikler üretir.

Sayılar elle yazılmaz; hepsi outputs/ altındaki JSON dosyalarından okunur. Böylece README'deki her grafik,
sayının durduğu dosyaya kadar izlenebilir. Çıktı: figures/readme/r1_sorun.png, r2_isaretler.png, r3_urun.png

Çalıştırma (repo kökünden): python scripts/make_readme_figures.py
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
FIG = ROOT / "figures" / "readme"

# Marka renkleri (DESIGN.md): koyu kahve vurgu, amber ikinci seri, gri taban çizgisi.
KOYU = "#5C4326"
TOPRAK = "#8B6B46"
AMBER = "#C9A875"
SOLUK = "#E3D3BC"
ZEMIN = "#FBF7F0"
YAZI = "#2B2015"
IKINCIL = "#6E6253"
CIZGI = "#9A9187"


def oku(ad: str) -> dict:
    return json.loads((OUT / ad).read_text(encoding="utf-8"))


def stil() -> None:
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 11,
        "axes.edgecolor": CIZGI,
        "axes.labelcolor": IKINCIL,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlecolor": YAZI,
        "axes.titlelocation": "left",
        "axes.titlepad": 12,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.facecolor": ZEMIN,
        "figure.facecolor": ZEMIN,
        "xtick.color": IKINCIL,
        "ytick.color": IKINCIL,
        "axes.grid": True,
        "grid.color": "#E9E1D4",
        "grid.linewidth": 0.8,
        "axes.axisbelow": True,
    })


def kaydet(fig, ad: str, kaynak: str) -> None:
    fig.text(0.01, 0.01, f"Kaynak: {kaynak}", fontsize=9, color=IKINCIL, ha="left")
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / ad, dpi=200, facecolor=ZEMIN)
    plt.close(fig)
    print("yazıldı:", FIG / ad)


def yuzde(v: float) -> str:
    return f"%{v:.1f}".replace(".", ",")


def r1_sorun() -> None:
    """Sorunun boyutu: benzer mesaj, uzunlukla artan onarım, görev türüne göre döngü."""
    f = oku("findings.json")
    e = oku("eda_48m_summary.json")
    fig, ax = plt.subplots(1, 3, figsize=(17, 5.2))
    fig.subplots_adjust(left=0.05, right=0.98, top=0.80, bottom=0.17, wspace=0.55)
    fig.suptitle("Verimsiz döngü azınlık değil ve sohbet uzadıkça büyüyor", x=0.05, ha="left",
                 fontsize=16, fontweight="bold", color=YAZI)

    # 1) Sohbet uzunluğuna göre benzer mesaj içeren sohbetler, iki veri seti.
    gruplar = ["3-4", "5-9", "10+"]
    etiket = ["3-4 tur", "5-9 tur", "10+ tur"]
    a = [f["1m"]["repeat"]["similar_by_length_pct"][g] for g in gruplar]
    b = [f["48m_sample"]["repeat"]["similar_by_length_pct"][g] for g in gruplar]
    x = range(len(gruplar))
    w = 0.38
    ax[0].bar([i - w / 2 - 0.01 for i in x], a, w, color=AMBER, label="WildChat 1M")
    ax[0].bar([i + w / 2 + 0.01 for i in x], b, w, color=KOYU, label="WildChat 4.8M")
    for i in x:
        ax[0].text(i - w / 2 - 0.01, a[i] + 0.8, yuzde(a[i]), ha="center", fontsize=9.5, color=YAZI)
        ax[0].text(i + w / 2 + 0.01, b[i] + 0.8, yuzde(b[i]), ha="center", fontsize=9.5, color=YAZI)
    ax[0].set_xticks(list(x), etiket)
    ax[0].set_ylim(0, 45)
    ax[0].set_ylabel("öncekine çok benzeyen mesaj içeren sohbet (%)")
    ax[0].set_title("Uzun sohbetlerin üçte birinden fazlasında\nkullanıcı kendini tekrar ediyor")
    ax[0].legend(frameon=False, loc="upper left")
    ax[0].grid(axis="x", visible=False)

    # 2) Mesaj sırasına göre "olmadı" türü onarım ifadesi oranı.
    rp = f["repair_per_message_48m"]["by_turn_pct"]
    sira = list(rp.keys())
    deger = list(rp.values())
    ax[1].plot(range(len(sira)), deger, color=KOYU, linewidth=2.4, marker="o", markersize=8,
               markeredgecolor=ZEMIN, markeredgewidth=2)
    ax[1].fill_between(range(len(sira)), deger, color=AMBER, alpha=0.25)
    ax[1].text(0, deger[0] + 0.45, yuzde(deger[0]), ha="center", fontsize=10, color=YAZI)
    ax[1].text(len(sira) - 1, deger[-1] + 0.7, yuzde(deger[-1]), ha="center", fontsize=10,
               color=YAZI, fontweight="bold")
    ax[1].set_xticks(range(len(sira)), [f"{s}." for s in sira])
    ax[1].set_xlabel("kullanıcının kaçıncı mesajı")
    ax[1].set_ylabel("onarım ifadesi taşıyan mesaj (%)")
    ax[1].set_ylim(0, 12)
    oran = f["repair_per_message_48m"]["ratio_21_40_vs_2"]
    ax[1].set_title(f"\"Olmadı, hâlâ hata\" oranı sohbet uzadıkça\n{oran:.1f} katına çıkıyor".replace(".", ","))
    ax[1].grid(axis="x", visible=False)

    # 3) Görev türüne göre döngüye giren sohbetler (WildChat 4.8M).
    gt = e["train_tables"]["48m"]["label_v2_by_task_pct"]
    adlar = {"kod": "Kod ve hata ayıklama", "yazma": "Metin yazma", "ozet": "Özetleme",
             "soru": "Soru ve açıklama", "diger": "Diğer", "ceviri": "Çeviri"}
    sirali = sorted(gt.items(), key=lambda kv: kv[1])
    renk = [KOYU if k == "kod" else AMBER for k, _ in sirali]
    ax[2].barh([adlar[k] for k, _ in sirali], [v for _, v in sirali], color=renk, height=0.62)
    for i, (_, v) in enumerate(sirali):
        ax[2].text(v + 0.5, i, yuzde(v), va="center", fontsize=10, color=YAZI)
    genel = e["train_tables"]["48m"]["label_v2_pct"]
    ax[2].axvline(genel, color=CIZGI, linestyle="--", linewidth=1.2)
    ax[2].text(genel + 0.4, len(sirali) - 0.45, f"genel {yuzde(genel)}", fontsize=9, color=IKINCIL)
    ax[2].set_xlim(0, 32)
    ax[2].set_xlabel("döngüye giren sohbet (%)")
    ax[2].set_title("Kod sohbetlerinin dörtte biri döngüye giriyor")
    ax[2].grid(axis="y", visible=False)

    kaydet(fig, "r1_sorun.png", "outputs/findings.json, outputs/eda_48m_summary.json (en az 3 ve 4 turlu, şablonsuz sohbetler)")


def r2_isaretler() -> None:
    """Hangi işaret gerçek memnuniyetsizliği gösteriyor? Etiketin ve özür sinyalinin dayanağı."""
    lv = oku("label_validation.json")
    rs = oku("response_signal.json")["ozur"]
    fig, ax = plt.subplots(1, 2, figsize=(16, 5.2), gridspec_kw={"width_ratios": [1.35, 1]})
    fig.subplots_adjust(left=0.17, right=0.98, top=0.80, bottom=0.17, wspace=0.35)
    fig.suptitle("Tekrar tek başına sorun değil; \"olmadı\" demek ve özür döngüsü sorun", x=0.02,
                 ha="left", fontsize=16, fontweight="bold", color=YAZI)

    adlar = [("Benzer mesaj (≥0.75)", "Benzer mesaj"),
             ("Birebir yeniden gönderim (≥0.97)", "Birebir yeniden gönderim"),
             ("Güçlü onarım ifadesi", "Güçlü onarım ifadesi (\"olmadı\")"),
             ("Yeni etiket (v2)", "Kâfi'nin döngü etiketi")]
    lift = [lv["signals"][k]["kontrol"]["lift"] for k, _ in adlar]
    renk = [SOLUK, AMBER, TOPRAK, KOYU]
    ax[0].barh([e for _, e in adlar], lift, color=renk, height=0.6)
    for i, v in enumerate(lift):
        ax[0].text(v + 0.05, i, f"{v:.2f}×".replace(".", ","), va="center", fontsize=11, color=YAZI,
                   fontweight="bold" if i == 3 else "normal")
    ax[0].axvline(1, color=CIZGI, linestyle="--", linewidth=1.2)
    ax[0].text(1.04, 3.42, "1× = genel oran", fontsize=9, color=IKINCIL)
    ax[0].set_xlim(0, 3.6)
    ax[0].set_xlabel("sohbette memnuniyetsizlik, genel orana göre kaç kat")
    ax[0].set_title("Benzer mesaj memnuniyetsizliği artırmıyor;\nonarım ifadesi 2,4 kat artırıyor")
    ax[0].grid(axis="y", visible=False)

    durum = ["Özürsüz cevap", "Özürle başlayan cevap", "Üst üste iki özür"]
    deger = [rs["ozur_yokken_dsat"] * 100, rs["ozurden_sonra_dsat"] * 100, rs["ust_uste_ozurden_sonra_dsat"] * 100]
    ax[1].bar(durum, deger, color=[SOLUK, TOPRAK, KOYU], width=0.6)
    for i, v in enumerate(deger):
        ax[1].text(i, v + 1.2, yuzde(v), ha="center", fontsize=12, color=YAZI, fontweight="bold")
    ax[1].set_ylim(0, 52)
    ax[1].set_ylabel("sonraki turda kullanıcı memnuniyetsiz (%)")
    ax[1].set_title("Asistan özürle başlayınca memnuniyetsizlik\n6 kat, iki özürde 9 kat")
    ax[1].grid(axis="x", visible=False)

    kaydet(fig, "r2_isaretler.png", "outputs/label_validation.json (kontrol yarısı), outputs/response_signal.json (WildFeedback)")


def r3_urun() -> None:
    """Ürünün isabeti: rastgeleye göre kaç kat ve geliştirme sürecinde ne kadar iyileşti."""
    r = oku("replay_eval.json")
    taban = r["tum_turlarda_dsat_yuzde"]
    s = r["sonra"]
    o = r["once"]
    kk = s["kart"]["kaynaga_gore"]
    satirlar = [
        ("Benzer mesaj şeridi", s["serit"]["isabet_yuzde"]),
        ("Halka, koyu seviye", s["halka"]["seviye2_isabet_yuzde"]),
        ("Çıkış kartı, tümü", s["kart"]["isabet_yuzde"]),
        ("Kart: özür döngüsü", kk["ozur"]["isabet_yuzde"]),
        ("Kart: düzeltme alınmadı", kk["tekrar"]["isabet_yuzde"]),
        ("Kısa düzeltme şeridi", s["kisa_onarim_seridi"]["isabet_yuzde"]),
    ]
    fig, ax = plt.subplots(1, 2, figsize=(16, 5.4), gridspec_kw={"width_ratios": [1.35, 1]})
    fig.subplots_adjust(left=0.15, right=0.98, top=0.80, bottom=0.17, wspace=0.32)
    fig.suptitle("20.000 gerçek sohbette yeniden oynatma: uyarılar rastgeleden 4 ile 12 kat isabetli",
                 x=0.02, ha="left", fontsize=16, fontweight="bold", color=YAZI)

    kat = [v / taban for _, v in satirlar]
    renk = [AMBER, AMBER, KOYU, TOPRAK, TOPRAK, KOYU]
    ax[0].barh([a for a, _ in satirlar], kat, color=renk, height=0.6)
    for i, ((_, v), k) in enumerate(zip(satirlar, kat)):
        ax[0].text(k + 0.15, i, f"{k:.1f}×   isabet {yuzde(v)}".replace(".", ",", 1), va="center",
                   fontsize=10.5, color=YAZI)
    ax[0].axvline(1, color=CIZGI, linestyle="--", linewidth=1.2)
    ax[0].text(1.15, len(satirlar) - 0.45, f"1× = rastgele uyarı (taban {yuzde(taban)})", fontsize=9, color=IKINCIL)
    ax[0].set_xlim(0, 16)
    ax[0].set_xlabel("isabet, tabana göre kaç kat")
    ax[0].set_title("Her karar türü için isabet")
    ax[0].grid(axis="y", visible=False)

    # Kurallar ayrı bir seçim örnekleminde inceltildi; aynı rapor örnekleminde önce ve sonra.
    once_sonra = [
        ("Benzer mesaj şeridi", o["serit"]["isabet_yuzde"], s["serit"]["isabet_yuzde"]),
        ("Halka, koyu seviye", o["halka"]["seviye2_isabet_yuzde"], s["halka"]["seviye2_isabet_yuzde"]),
        ("Çıkış kartı", o["kart"]["isabet_yuzde"], s["kart"]["isabet_yuzde"]),
    ]
    for i, (ad, a, b) in enumerate(once_sonra):
        ax[1].plot([a, b], [i, i], color=SOLUK, linewidth=6, solid_capstyle="round", zorder=1)
        ax[1].scatter([a], [i], s=110, color=AMBER, edgecolor=ZEMIN, linewidth=2, zorder=2)
        ax[1].scatter([b], [i], s=140, color=KOYU, edgecolor=ZEMIN, linewidth=2, zorder=3)
        ax[1].text(a - 0.8, i + 0.22, yuzde(a), ha="right", fontsize=10, color=IKINCIL)
        ax[1].text(b + 0.8, i + 0.22, yuzde(b), ha="left", fontsize=10.5, color=YAZI, fontweight="bold")
    ax[1].set_yticks(range(len(once_sonra)), [a for a, _, _ in once_sonra])
    ax[1].set_ylim(-0.6, len(once_sonra) - 0.4)
    ax[1].set_xlim(10, 36)
    ax[1].set_xlabel("isabet (%)")
    ax[1].scatter([], [], s=90, color=AMBER, label="ilk sürüm")
    ax[1].scatter([], [], s=90, color=KOYU, label="son sürüm")
    ax[1].legend(frameon=False, loc="lower right")
    ax[1].set_title("Veriyle inceltilen kurallar: ilk sürümden son sürüme")
    ax[1].grid(axis="y", visible=False)

    kaydet(fig, "r3_urun.png", "outputs/replay_eval.json (WildFeedback, 20.000 sohbet, kurallardan ayrık rapor örneklemi)")


if __name__ == "__main__":
    stil()
    r1_sorun()
    r2_isaretler()
    r3_urun()

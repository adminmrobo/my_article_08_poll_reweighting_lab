"""python scripts/weekly/test_weekly.py — 계산과 이름 맞추기 점검"""
import unittest
from schema import *; from aggregate import build, check, load, week
def P(i, f, s, e, m="무선ARS(100)"): return dict(zip(POLL_COLS, [i, f, f, s, e, m, "1000", "시험"]))
def V(i, v, k="전체", g="전체", n="1000", it="민주당"): return dict(zip(VAL_COLS, [i, k, g, n, it, str(v)]))
class T(unittest.TestCase):
    def test_names(self):
        for a, b in {"경기/인천": "인천·경기", "인천·경기": "인천·경기", "대전/세종/충청": "대전·세종·충청", "광주/전라": "광주·전라", "광주/전남/전북": "광주·전라", "부울경": "부산·울산·경남", "부산/울산/경남": "부산·울산·경남", "대구/경북": "대구·경북", "강원/제주": "강원·제주", "강원특별자치도": "강원", "서울특별시": "서울", "인천": None, "전북": None, "합계": None}.items(): self.assertEqual(region(a), b, a)
        for a, b in {"만18~29세": "18~29세", "18-29세": "18~29세", "30대": "30대", "60~69세": "60대", "60세 이상": None, "70세 이상": "70세 이상", "70대 이상": "70세 이상"}.items(): self.assertEqual(age(a), b, a)
        self.assertEqual(mode("무선ARS(97.8)+유선전화면접(2.2)"), "ARS")
    def test_mean_and_change(self):
        p = [P("1", "가", "2026-12-07", "2026-12-08"), P("2", "가", "2026-12-10", "2026-12-11"), P("3", "나", "2026-12-12", "2026-12-13"), P("4", "가", "2026-12-14", "2026-12-15"), P("5", "다", "2026-12-14", "2026-12-15")]
        r = build(p, [V("1", 30), V("2", 34), V("3", 50), V("4", 35), V("5", 10)]); d = r["data"]["ARS"]["전체"]["전체"]
        self.assertEqual(r["weeks"], ["2026-12-07", "2026-12-14"])
        self.assertEqual(d["2026-12-07"]["민주당"]["v"], 41)      # (평균(30,34)+50)/2
        x = d["2026-12-14"]["민주당"]; self.assertEqual((x["v"], x["d"], x["dc"]), (22.5, 3, 1))   # 가만 비교: 35-32
        self.assertAlmostEqual(d["2026-12-07"]["민주당"]["e"], 1.96*((((30*70+34*66)/1000/4)+2.5)/4)**.5, 2)
    def test_small_group(self):
        r = build([P("1", "가", "2026-12-07", "2026-12-08")], [V("1", 30), V("1", 60, "지역", "제주", "12"), V("1", 60, "지역", "서울", "180")])
        self.assertEqual(list(r["data"]["ARS"]["지역"]), ["서울"])
    def test_verify_blocks(self):
        import copy
        from import_tables import SHOW, verify
        base = dict(zip(SHOW, [30., 40., 5., 1., 2., 2., 18., 2.])); hi = {**base, "민주당": 60., "국민의힘": 10.}; lo = {**base, "민주당": 20., "국민의힘": 50.}
        R = [("전체", "전체", 1000, 1000, base), ("지역", "광주·전라", 250, 250, hi), ("지역", "서울", 750, 750, lo)]+[("성별", g, 500, 500, dict(base)) for g in GROUPS["성별"]]+[("연령", g, 100, 100, dict(base)) for g in GROUPS["연령"]]
        verify("1", R, base, 1000, .4)
        bad = copy.deepcopy(R); bad[1][4].update({"민주당": 10., "국민의힘": 60.})
        for r, nat, n in ((bad, base, 1000), (R, {**base, "민주당": 31.}, 1000), (R, base, 999), (R[:-1], base, 1000)):
            with self.assertRaises(ValueError): verify("1", r, nat, n, .4)
    def test_dates(self):
        from update import dates
        for a, b in {"23.10.31.~11.02.": ("2023-10-31", "2023-11-02"), "23.10.29..~30.": ("2023-10-29", "2023-10-30"), "25.12.31./26.01.02.": ("2025-12-31", "2026-01-02"), "25.01.02.": ("2025-01-02",)*2, "24.12.29.~31.": ("2024-12-29", "2024-12-31")}.items(): self.assertEqual(dates(a), b)
    def test_stored(self):
        p, v = load(); self.assertEqual(check(p, v), []); self.assertEqual(week("2026-12-27"), "2026-12-21")
if __name__ == "__main__": unittest.main()

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 여론조사 보정 연구실 (특별편 X1)

강성 지지층이 더 많이 답하는 여론조사로 유권자 전체의 생각을 추정하는 방법을 다루는 저장소입니다.
글 · 안상선 ((주)M-Robo 대표) · AI 보조 제작

| 파일 | 내용 |
|---|---|
| `index.html` | 첫 화면 (GitHub Pages) |
| `X1_poll_reweighting.html` | 해설 페이지 v2 — 보정법 다섯 단계 + 배경 문헌 + 가상 세계 설정·현실성 점검 + 프로그램 비교 결과 + 공표 점검표 (단일 HTML) |
| `pollcal/` | 보정법 비교 프로그램 (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | 프로그램 실행 결과 (7 시나리오 × 100번 × 방법 7). 해설 페이지가 이 파일을 그대로 싣는다 |
| `frame_v0.html` | 사후층화 표 v0 결과 페이지 (임시판) |
| `data/frame_v0_with_pastvote.csv` | 연령 6 × 성별 2 × 시도 17 × 2025 대선 지난 투표 5 = 1,020칸 |
| `data/frame_v0_age_sex_prov_edu.csv` | 연령 6 × 성별 2 × 시도 17 × 학력 4 = 816칸 |
| `data/frame_v0_checks.json` | 맞춤 오차, 전국 재현값, 출구조사 대비, 시도별 출처 표시, 가정 |
| `data/kep_exitpoll_2025_age_sex.csv` | 방송3사 출구조사 연령·성별 득표 (보도 기준) |
| `scripts/build_frame.py` | 사후층화 표 만들기 |
| `scripts/region_2025.py` | 시도별 득표·투표율 (출처 표시 포함, 선관위 원본으로 교체 예정) |
| `scripts/make_poststrat_frame.py` | 가상 한국인 원자료에서 정확한 표 만들기 (PC에서 실행) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` 다시 만들기 |
| `docs/IMG_X1_poll_reweighting.md` | 해설 페이지 이미지 제작 명세서 |
| `docs/KG_00_registry_X1_additions.json` | 지식 그래프 등록부 추가분 |

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 보정법 비교 프로그램 (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 설정은 `pollcal/config.py` 한 곳에 있고, 값마다 근거(자료 / 맞춤 / 가정)를 표시했다.
- 비교하는 방법: 원시 평균, 사후층화, 레이킹(지난 투표), MRP(라플라스 근사 베이지안), XGBoost·LightGBM + 사후층화, 원래 working paper의 3단계 가중식(기준선).
- 평가: 참값 대비 평균 오차·평균 제곱근 오차, 95% 구간 포함률, 유효 표본, 계산 시간(실행 환경 기록), 기여 분해, 선거 단위 교차검증, 공개 결과표 점검 예시.

## 사후층화 표 다시 만들기

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 주의

- `frame_v0`은 임시판입니다. 가상 한국인 결합 분포는 변수 쌍별 집계표 6개로 근사했고, 시도별 득표 일부는 출구조사로 보충했습니다. 각 값의 출처는 `frame_v0.html`과 `data/frame_v0_checks.json`에 표시되어 있습니다.
- 가상 한국인 데이터에는 정치 성향 변수가 없습니다. 지난 투표 층은 시도별 득표와 출구조사로 추정한 값입니다.
- 이 표로 만든 수치를 실제 여론조사 결과처럼 공표하지 마세요.

## 출처와 라이선스

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (보고서·집계 CC BY 4.0)
- 캐릭터 그림: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 선거 수치: 노컷뉴스·디지털타임스·머니투데이·한국경제 보도 (2025-06), 원본은 중앙선거관리위원회

---

<a id="en"></a>

# Poll Reweighting Lab (Special Edition X1)

A repository on estimating the opinions of the whole electorate from polls where strongly partisan supporters respond more often.
By Ahn Sangsun (CEO, M-Robo Inc.) · AI-assisted production

| Files | Content |
|---|---|
| `index.html` | Front page (GitHub Pages) |
| `X1_poll_reweighting.html` | Explainer page v2 — five correction steps + background literature + synthetic-world setup and realism checks + program comparison results + publication checklist (single HTML) |
| `pollcal/` | Correction method comparison program (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Program output (7 scenarios × 100 runs × 7 methods). The explainer page embeds this file directly |
| `frame_v0.html` | Post-stratification frame v0 results page (provisional) |
| `data/frame_v0_with_pastvote.csv` | Age 6 × Sex 2 × Province 17 × 2025 presidential election last vote 5 = 1,020 cells |
| `data/frame_v0_age_sex_prov_edu.csv` | Age 6 × sex 2 × region 17 × education 4 = 816 cells |
| `data/frame_v0_checks.json` | Calibration error, national reproduction value, comparison with exit poll, per-region source marks, assumptions |
| `data/kep_exitpoll_2025_age_sex.csv` | Exit poll age and sex vote shares from the three broadcasters (as reported) |
| `scripts/build_frame.py` | Building the post-stratification frame |
| `scripts/region_2025.py` | Regional vote shares and turnout (with source marks; to be replaced with NEC source) |
| `scripts/make_poststrat_frame.py` | Build an exact frame from the synthetic Korean microdata (run on PC) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Rebuild `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Specification for producing the explainer page images |
| `docs/KG_00_registry_X1_additions.json` | Additions to the knowledge graph registry |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector at the top of the menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first open a Korean page, if your browser language is supported, you are moved to that language edition. If you open a translated address, it opens as-is.
- Append `?lang=en` or similar to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Correction method comparison program (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Settings live in one place, `pollcal/config.py`, and each value is marked with its basis (source / calibration / assumption).
- Methods compared: raw mean, post-stratification, raking (past vote), MRP (Laplace-approximate Bayes), XGBoost/LightGBM + post-stratification, and the three-step weighting from the original working paper (baseline).
- Evaluation: mean error and root-mean-square error against the true value, 95% interval coverage, effective sample size, computation time (recorded for the run environment), contribution breakdown, election-level cross-validation, and a published-table check example.

## Rebuild the post-stratification frame

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Caution

- `frame_v0` is a provisional version. The synthetic Korean joint distribution is approximated from six pairwise cross-tabulations, and some regional vote shares are filled from exit polls. The source of each value is marked in `frame_v0.html` and `data/frame_v0_checks.json`.
- The synthetic Korean data has no political-leaning variable. The past-vote layer is a value estimated from regional vote shares and exit polls.
- Do not publish figures built from this table as if they were actual poll results.

## Sources and licenses

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (report and tabulations CC BY 4.0)
- Character art: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Election figures: NocutNews, Digital Times, Money Today, Hankyung reports (2025-06); originals from the National Election Commission

---

<a id="zh"></a>

# 民调校正研究室（特别篇 X1）

这是一个仓库，讨论如何通过强烈支持者更多参与的民调，来推断整体选民的看法。
作者：安相善（M-Robo 公司 CEO）· AI 协助制作

| 文件 | 内容 |
|---|---|
| `index.html` | 首页（GitHub Pages） |
| `X1_poll_reweighting.html` | 解说页面 v2 — 校正方法五个步骤 + 背景文献 + 虚拟世界设定与合理性检验 + 方法比较结果 + 发布检查清单（单一 HTML） |
| `pollcal/` | 校正方法比较程序（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | 程序运行结果（7个情景 × 100次 × 方法7）。解说页面直接引用此文件 |
| `frame_v0.html` | 事后分层表 v0 结果页面（临时版） |
| `data/frame_v0_with_pastvote.csv` | 年龄6 × 性别2 × 地区17 × 2025总统选举上次投票5 = 1,020个格子 |
| `data/frame_v0_age_sex_prov_edu.csv` | 年龄6 × 性别2 × 地区17 × 学历4 = 816个格子 |
| `data/frame_v0_checks.json` | 误差、全国重现值、与出口民调对比、各地区来源标记、假设 |
| `data/kep_exitpoll_2025_age_sex.csv` | 方送三台出口民调的年龄、性别得票（报道数据） |
| `scripts/build_frame.py` | 制作事后分层表 |
| `scripts/region_2025.py` | 各地区得票与投票率（含来源标记，计划替换为选举委员会原始数据） |
| `scripts/make_poststrat_frame.py` | 用虚拟韩国人原始数据生成精确表（在电脑上运行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | 重新生成 `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | 解说页面配图制作说明书 |
| `docs/KG_00_registry_X1_additions.json` | 知识图谱登记册新增部分 |

## 语言

本系列可用韩文原版以及6种外语版本阅读。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言将保存在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，将自动跳转到对应语言版本。若通过译文地址访问，则直接打开该版本。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 立即查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 校正方法比较程序（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 所有设置集中在 `pollcal/config.py` 中，每个数值均标注依据（数据 / 校准 / 假设）。
- 比较方法：原始平均、事后分层、Raking（上次投票）、MRP（Laplace 近似贝叶斯）、XGBoost·LightGBM + 事后分层，以及原始 working paper 的三步加权公式（基准线）。
- 评估指标：与真值相比的平均误差与均方根误差、95%区间覆盖率、有效样本量、计算时间（记录运行环境）、贡献分解、按选举单位的交叉验证，以及公开结果表的检查示例。

## 重新制作事后分层表

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` 为临时版本。虚拟韩国人的联合分布由6个两两汇总表近似，部分地区得票以出口民调补充。各数值的来源标注于 `frame_v0.html` 与 `data/frame_v0_checks.json` 中。
- 虚拟韩国人数据中没有政治倾向变量。上次投票群体是根据地区得票与出口民调估算的数值。
- 请勿将依据本表得出的数字当作真实民调结果公布。

## 来源与许可

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（报告与汇总 CC BY 4.0）
- 角色插画：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 选举数据：NoCut News、Digital Times、Money Today、Hankyung 报道（2025-06），原始来源为中央选举管理委员会

---

<a id="ja"></a>

# 世論調査補正研究室（特別編 X1）

熱心な支持層がより多く答える世論調査で、有権者全体の考えを推定する方法を扱うリポジトリです。
文・安相善（株式会社M-Robo 代表）· AI補助で制作

| ファイル | 内容 |
|---|---|
| `index.html` | トップページ（GitHub Pages） |
| `X1_poll_reweighting.html` | 解説ページ v2 — 補正法5段階 + 背景文献 + 仮想世界の設定・現実性チェック + プログラム比較結果 + 公表チェックリスト（単一 HTML） |
| `pollcal/` | 補正法比較プログラム（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | プログラムの実行結果（7シナリオ × 100回 × 方法7）。解説ページがこのファイルをそのまま読み込む |
| `frame_v0.html` | 事後層化表 v0 の結果ページ（暫定版） |
| `data/frame_v0_with_pastvote.csv` | 年齢6 × 性別2 × 地域17 × 2025年大統領選の前回投票5 = 1,020セル |
| `data/frame_v0_age_sex_prov_edu.csv` | 年齢6 × 性別2 × 地域17 × 学歴4 = 816セル |
| `data/frame_v0_checks.json` | 合わせ込みの誤差、全国の再現値、出口調査との比較、地域別の出典表示、仮定 |
| `data/kep_exitpoll_2025_age_sex.csv` | 放送3社の出口調査による年齢・性別の得票（報道基準） |
| `scripts/build_frame.py` | 事後層化表の作り方 |
| `scripts/region_2025.py` | 地域別の得票・投票率（出典表示付き、選管の原データへの置き換え予定） |
| `scripts/make_poststrat_frame.py` | 仮想韓国人の原データから正確な表を作る（PCで実行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` の作り直し |
| `docs/IMG_X1_poll_reweighting.md` | 解説ページの画像制作仕様書 |
| `docs/KG_00_registry_X1_additions.json` | 知識グラフの登録簿への追加分 |

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 補正法比較プログラム（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 設定は `pollcal/config.py` の一か所にあり、値ごとに根拠（資料 / 合わせ込み / 仮定）を示しています。
- 比較する方法：単純平均、事後層化、レイキング（前回投票）、MRP（ラプラス近似のベイズ）、XGBoost・LightGBM + 事後層化、元のワーキングペーパーの3段階加重式（基準線）。
- 評価：真の値に対する平均誤差・二乗平均平方根誤差、95%区間の被覆率、有効標本数、計算時間（実行環境を記録）、寄与の分解、選挙単位の交差検証、公開結果表のチェック例。

## 事後層化表の作り直し

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` は暫定版です。仮想韓国人の結合分布は変数ペアごとの集計表6個で近似し、地域別得票の一部は出口調査で補完しました。各値の出典は `frame_v0.html` と `data/frame_v0_checks.json` に示しています。
- 仮想韓国人データには政治志向の変数がありません。前回投票層は、地域別得票と出口調査から推定した値です。
- この表で作った数値を、実際の世論調査結果として公表しないでください。

## 出典とライセンス

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（報告書・集計は CC BY 4.0）
- キャラクター画像：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 選挙の数値：ノーカットニュース・デジタルタイムズ・マネートゥデイ・韓国経済の報道（2025-06）、原典は中央選挙管理委員会

---

<a id="uz"></a>

# So‘rov tuzatish laboratoriyasi (maxsus son X1)

Faol qo‘llab-quvvatlovchilar ko‘proq javob beradigan so‘rovdan butun saylovchilar fikrini taxmin qilish usulini o‘rganadigan ombor.
Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari) · AI yordamida tayyorlangan

| Fayllar | Mazmun |
|---|---|
| `index.html` | Bosh sahifa (GitHub Pages) |
| `X1_poll_reweighting.html` | Sharh sahifasi v2 — tuzatish usulining besh bosqichi + ilmiy adabiyot + sun‘iy dunyo sozlamalari va realligini tekshirish + dasturlar taqqoslash natijalari + e‘lon qilish nazorat ro‘yxati (bitta HTML) |
| `pollcal/` | Tuzatish usullarini taqqoslash dasturi (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Dastur natijasi (7 ssenariy × 100 marta × 7 usul). Sharh sahifasi shu faylni o‘zgartirmasdan ko‘rsatadi |
| `frame_v0.html` | Post-stratifikatsiya jadvali v0 natija sahifasi (vaqtinchalik variant) |
| `data/frame_v0_with_pastvote.csv` | Yosh 6 × jins 2 × shahar/viloyat 17 × 2025 prezident saylovi oldingi saylov 5 = 1 020 katak |
| `data/frame_v0_age_sex_prov_edu.csv` | Yosh 6 × jins 2 × viloyat 17 × ta‘lim 4 = 816 katakcha |
| `data/frame_v0_checks.json` | Xato chegarasi, milliy takror qiymat, chiqish so‘rovi bilan solishtirish, viloyat manbalarining belgilari, taxminlar |
| `data/kep_exitpoll_2025_age_sex.csv` | KBS, MBC, SBS chiqish so‘rovi yosh va jins bo‘yicha ovozlari (e‘lon qilingan ma‘lumot) |
| `scripts/build_frame.py` | Post-stratifikatsiya jadvalini tuzish |
| `scripts/region_2025.py` | Viloyat bo‘yicha ovozlar va faollik (manbalar belgilari bilan, Saylov komissiyasining asl ma‘lumotlari bilan almashtiriladi) |
| `scripts/make_poststrat_frame.py` | Sun‘iy koreys aholisi asl ma‘lumotlaridan aniq jadval tuzish (kompyuterda ishga tushiriladi) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` ni qayta tuzish |
| `docs/IMG_X1_poll_reweighting.md` | Sharh sahifasi rasmlarini ishlab chiqarish spetsifikatsiyasi |
| `docs/KG_00_registry_X1_additions.json` | Bilim grafigi reyestriga qo‘shimchalar |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi variantda o‘qilishi mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi variantga o‘tiladi. Tarjima manzili orqali kirsangiz, shu holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, shu tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzatish usullarini taqqoslash dasturi (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Sozlamalar `pollcal/config.py` faylining bir joyida turadi, har bir qiymat asosi bilan (ma‘lumot / moslash / taxmin) belgilangan.
- Taqqoslanadigan usullar: xom o‘rtacha, post-stratifikatsiya, raking (o‘tgan ovoz), MRP (Laplas yaqinlashuvi bilan Bayes), XGBoost·LightGBM + post-stratifikatsiya, asl working paper dagi uch bosqichli og‘irlash formulasi (asos chizig‘i).
- Baholash: haqiqiy qiymatdan o‘rtacha xato va o‘rtacha kvadrat xato, 95% oraliq qamrovi, samarali hajm, hisoblash vaqti (muhit yozib olinadi), hissa taqsimoti, saylov birligi bo‘yicha o‘zaro tekshiruv, ochiq natijalar jadvalini tekshirish misoli.

## Post-stratifikatsiya jadvalini qayta tuzish

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Ogohlantirish

- `frame_v0` vaqtinchalik variant. Sun‘iy koreys aholisi birikma taqsimoti 6 ta juftlik jadvali bilan taxminiy tiklangan, viloyat ovozlarining bir qismi chiqish so‘rovi bilan to‘ldirilgan. Har bir qiymatning manbasi `frame_v0.html` va `data/frame_v0_checks.json` da ko‘rsatilgan.
- Sun‘iy koreys aholisi ma‘lumotlarida siyosiy moyillik o‘zgaruvchisi yo‘q. O‘tgan ovoz qatlamlari viloyat bo‘yicha ovozlar va chiqish so‘rovi orqali taxmin qilingan qiymatlar.
- Bu jadval bilan olingan raqamlarni haqiqiy so‘rov natijasi sifatida e‘lon qilmang.

## Manbalar va litsenziya

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (hisobot va yig‘indilar CC BY 4.0)
- Personaj rasmlari: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Saylov raqamlari: Nocut News, Digital Times, Money Today, Hankyung xabarlari (2025-06), asl manba — Markaziy saylov komissiyasi

---

<a id="ru"></a>

# Лаборатория взвешивания опросов (спецвыпуск X1)

Репозиторий о том, как по опросу, где охотнее отвечают сторонники крайних взглядов, оценить мнение всех избирателей.
Автор: Ahn Sangsun (генеральный директор M-Robo) · создано с помощью ИИ

| Файлы | Содержание |
|---|---|
| `index.html` | Первая страница (GitHub Pages) |
| `X1_poll_reweighting.html` | Страница-пояснение v2 — пять шагов взвешивания + литература + настройка выдуманного мира и проверка правдоподобия + результаты сравнения программ + чек-лист публикации (один HTML) |
| `pollcal/` | Программа сравнения методов взвешивания (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Результаты программы (7 сценариев × 100 повторов × 7 методов). Страница-пояснение берёт этот файл как есть |
| `frame_v0.html` | Страница результатов таблицы постратификации v0 (черновик) |
| `data/frame_v0_with_pastvote.csv` | Возраст 6 × пол 2 × регион 17 × итоги прошлых выборов 2025 года 5 = 1 020 ячеек |
| `data/frame_v0_age_sex_prov_edu.csv` | Возраст 6 × пол 2 × регион 17 × образование 4 = 816 ячеек |
| `data/frame_v0_checks.json` | Ошибка подгонки, воспроизведение итогов по стране, сравнение с экзит-полом, отметки источников по регионам, допущения |
| `data/kep_exitpoll_2025_age_sex.csv` | Экзит-пол трёх телеканалов по возрасту и полу (по публикациям СМИ) |
| `scripts/build_frame.py` | Как построить таблицу постратификации |
| `scripts/region_2025.py` | Голоса и явка по регионам (с отметками источников, будут заменены данными ЦИК) |
| `scripts/make_poststrat_frame.py` | Точная таблица из исходных данных синтетических корейцев (запускается на ПК) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Пересоздание `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Спецификация изображений для страницы-пояснения |
| `docs/KG_00_registry_X1_additions.json` | Дополнения реестра графа знаний |

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы будете перенаправлены на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть нужный язык сразу, добавьте в конец адреса `?lang=en` (или другой код).
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Программа сравнения методов взвешивания (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Настройки находятся в одном месте, `pollcal/config.py`, и у каждого значения указано основание (данные / подгонка / допущение).
- Сравниваемые методы: сырое среднее, постратификация, рейкинг (по прошлому голосованию), MRP (байесовское с аппроксимацией Лапласа), XGBoost·LightGBM + постратификация и трёхшаговая формула из исходной рабочей статьи (базовая линия).
- Оценка: средняя ошибка и среднеквадратичная ошибка относительно истинного значения, доля попаданий в 95% интервал, эффективный размер выборки, время расчёта (с записью среды выполнения), разложение вклада, перекрёстная проверка по выборам, пример проверки опубликованных таблиц.

## Пересоздание таблицы постратификации

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Внимание

- `frame_v0` — черновик. Совместное распределение синтетических корейцев приближено по шести таблицам попарных связей, а часть голосов по регионам дополнена экзит-полом. Источник каждого значения указан в `frame_v0.html` и `data/frame_v0_checks.json`.
- В данных синтетических корейцев нет переменной политических предпочтений. Слой прошлого голосования — оценка по результатам по регионам и экзит-полу.
- Не публикуйте цифры, полученные по этой таблице, как настоящие результаты опроса.

## Источники и лицензии

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (отчёт и сводные таблицы CC BY 4.0)
- Изображения персонажей: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Данные выборов: публикации Nocut News, Digital Times, Money Today, Hankyung (июнь 2025), первоисточник — Центральная избирательная комиссия

---

<a id="vi"></a>

# Phòng thí nghiệm hiệu chỉnh khảo sát ý kiến (Số đặc biệt X1)

Kho lưu trữ về cách ước lượng quan điểm của toàn bộ cử tri từ khảo sát mà người ủng hộ mạnh trả lời nhiều hơn.
Ahn Sangsun (Giám đốc điều hành M-Robo) · Có sự hỗ trợ của AI

| Tệp | Nội dung |
|---|---|
| `index.html` | Trang chủ (GitHub Pages) |
| `X1_poll_reweighting.html` | Trang giải thích v2 — năm bước hiệu chỉnh + tài liệu nền + thiết lập thế giới giả lập và kiểm tra tính thực tế + kết quả so sánh chương trình + bảng kiểm trước khi công bố (một HTML) |
| `pollcal/` | Chương trình so sánh phương pháp hiệu chỉnh (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Kết quả chạy chương trình (7 kịch bản × 100 lần × 7 phương pháp). Trang giải thích nhúng nguyên file này |
| `frame_v0.html` | Trang kết quả bảng hậu phân tầng v0 (bản tạm thời) |
| `data/frame_v0_with_pastvote.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × bầu cử tổng thống 2025 5 = 1.020 ô |
| `data/frame_v0_age_sex_prov_edu.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × học vấn 4 = 816 ô |
| `data/frame_v0_checks.json` | Sai số đo lường, tái tạo toàn quốc, so với khảo sát đầu ra, ký hiệu nguồn theo tỉnh/thành, các giả định |
| `data/kep_exitpoll_2025_age_sex.csv` | Số phiếu theo tuổi·giới của khảo sát đầu ra KBS·MBC·SBS (theo báo chí) |
| `scripts/build_frame.py` | Làm bảng hậu phân tầng |
| `scripts/region_2025.py` | Số phiếu và tỷ lệ đi bầu theo tỉnh/thành (có ký hiệu nguồn, dự kiến thay bằng số liệu gốc của Ủy ban Bầu cử) |
| `scripts/make_poststrat_frame.py` | Tạo bảng chính xác từ dữ liệu gốc cử tri giả lập (chạy trên máy tính cá nhân) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Dựng lại `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Bản đặc tả hình ảnh trang giải thích |
| `docs/KG_00_registry_X1_additions.json` | Phần bổ sung vào sổ đăng ký đồ thị tri thức |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong ô 🌐 ngôn ngữ ở menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` (ví dụ) vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Chương trình so sánh phương pháp hiệu chỉnh (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Cấu hình nằm trong một file `pollcal/config.py`, mỗi giá trị đều ghi rõ căn cứ (dữ liệu / tự chỉnh / giả định).
- Các phương pháp so sánh: trung bình thô, hậu phân tầng, raking (bầu cử trước), MRP (xấp xỉ Laplace Bayes), XGBoost·LightGBM + hậu phân tầng, và công thức trọng số ba bước của working paper gốc (mốc so sánh).
- Đánh giá: sai số trung bình và căn bậc hai sai số bình phương so với giá trị thật, tỷ lệ khoảng tin cậy 95% chứa giá trị thật, cỡ mẫu hiệu dụng, thời gian tính (ghi lại môi trường chạy), phân rã đóng góp, kiểm định chéo theo cuộc bầu cử, ví dụ kiểm tra bảng kết quả công khai.

## Làm lại bảng hậu phân tầng

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Lưu ý

- `frame_v0` là bản tạm thời. Phân bố kết hợp cử tri giả lập được xấp xỉ bằng 6 bảng tổng hợp cặp biến, và một phần số phiếu theo tỉnh/thành được bổ sung từ khảo sát đầu ra. Nguồn của từng giá trị được ghi trong `frame_v0.html` và `data/frame_v0_checks.json`.
- Dữ liệu cử tri giả lập không có biến xu hướng chính trị. Lớp bầu cử trước là giá trị ước tính từ số phiếu theo tỉnh/thành và khảo sát đầu ra.
- Đừng công bố các con số tạo từ bảng này như kết quả khảo sát ý kiến thực.

## Nguồn và giấy phép

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (báo cáo·tổng hợp CC BY 4.0)
- Hình nhân vật: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Số liệu bầu cử: báo chí NoCut News, Digital Times, Money Today, Hankyung (2025-06); nguồn gốc là Ủy ban Bầu cử Trung ương

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Poll Reweighting Lab (Special Edition X1)

A repository on estimating the opinions of the whole electorate from polls where strongly partisan supporters respond more often.
By Ahn Sangsun (CEO, M-Robo Inc.) · AI-assisted production

| Files | Content |
|---|---|
| `index.html` | Front page (GitHub Pages) |
| `X1_poll_reweighting.html` | Explainer page v2 — five correction steps + background literature + synthetic-world setup and realism checks + program comparison results + publication checklist (single HTML) |
| `pollcal/` | Correction method comparison program (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Program output (7 scenarios × 100 runs × 7 methods). The explainer page embeds this file directly |
| `frame_v0.html` | Post-stratification frame v0 results page (provisional) |
| `data/frame_v0_with_pastvote.csv` | Age 6 × Sex 2 × Province 17 × 2025 presidential election last vote 5 = 1,020 cells |
| `data/frame_v0_age_sex_prov_edu.csv` | Age 6 × sex 2 × region 17 × education 4 = 816 cells |
| `data/frame_v0_checks.json` | Calibration error, national reproduction value, comparison with exit poll, per-region source marks, assumptions |
| `data/kep_exitpoll_2025_age_sex.csv` | Exit poll age and sex vote shares from the three broadcasters (as reported) |
| `scripts/build_frame.py` | Building the post-stratification frame |
| `scripts/region_2025.py` | Regional vote shares and turnout (with source marks; to be replaced with NEC source) |
| `scripts/make_poststrat_frame.py` | Build an exact frame from the synthetic Korean microdata (run on PC) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Rebuild `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Specification for producing the explainer page images |
| `docs/KG_00_registry_X1_additions.json` | Additions to the knowledge graph registry |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector at the top of the menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first open a Korean page, if your browser language is supported, you are moved to that language edition. If you open a translated address, it opens as-is.
- Append `?lang=en` or similar to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Correction method comparison program (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Settings live in one place, `pollcal/config.py`, and each value is marked with its basis (source / calibration / assumption).
- Methods compared: raw mean, post-stratification, raking (past vote), MRP (Laplace-approximate Bayes), XGBoost/LightGBM + post-stratification, and the three-step weighting from the original working paper (baseline).
- Evaluation: mean error and root-mean-square error against the true value, 95% interval coverage, effective sample size, computation time (recorded for the run environment), contribution breakdown, election-level cross-validation, and a published-table check example.

## Rebuild the post-stratification frame

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Caution

- `frame_v0` is a provisional version. The synthetic Korean joint distribution is approximated from six pairwise cross-tabulations, and some regional vote shares are filled from exit polls. The source of each value is marked in `frame_v0.html` and `data/frame_v0_checks.json`.
- The synthetic Korean data has no political-leaning variable. The past-vote layer is a value estimated from regional vote shares and exit polls.
- Do not publish figures built from this table as if they were actual poll results.

## Sources and licenses

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (report and tabulations CC BY 4.0)
- Character art: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Election figures: NocutNews, Digital Times, Money Today, Hankyung reports (2025-06); originals from the National Election Commission

---

<a id="en"></a>

# Poll Reweighting Lab (Special Edition X1)

A repository on estimating the opinions of the whole electorate from polls where strongly partisan supporters respond more often.
By Ahn Sangsun (CEO, M-Robo Inc.) · AI-assisted production

| Files | Content |
|---|---|
| `index.html` | Front page (GitHub Pages) |
| `X1_poll_reweighting.html` | Explainer page v2 — five correction steps + background literature + synthetic-world setup and realism checks + program comparison results + publication checklist (single HTML) |
| `pollcal/` | Correction method comparison program (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Program output (7 scenarios × 100 runs × 7 methods). The explainer page embeds this file directly |
| `frame_v0.html` | Post-stratification frame v0 results page (provisional) |
| `data/frame_v0_with_pastvote.csv` | Age 6 × Sex 2 × Province 17 × 2025 presidential election last vote 5 = 1,020 cells |
| `data/frame_v0_age_sex_prov_edu.csv` | Age 6 × sex 2 × region 17 × education 4 = 816 cells |
| `data/frame_v0_checks.json` | Calibration error, national reproduction value, comparison with exit poll, per-region source marks, assumptions |
| `data/kep_exitpoll_2025_age_sex.csv` | Exit poll age and sex vote shares from the three broadcasters (as reported) |
| `scripts/build_frame.py` | Building the post-stratification frame |
| `scripts/region_2025.py` | Regional vote shares and turnout (with source marks; to be replaced with NEC source) |
| `scripts/make_poststrat_frame.py` | Build an exact frame from the synthetic Korean microdata (run on PC) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Rebuild `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Specification for producing the explainer page images |
| `docs/KG_00_registry_X1_additions.json` | Additions to the knowledge graph registry |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector at the top of the menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first open a Korean page, if your browser language is supported, you are moved to that language edition. If you open a translated address, it opens as-is.
- Append `?lang=en` or similar to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Correction method comparison program (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Settings live in one place, `pollcal/config.py`, and each value is marked with its basis (source / calibration / assumption).
- Methods compared: raw mean, post-stratification, raking (past vote), MRP (Laplace-approximate Bayes), XGBoost/LightGBM + post-stratification, and the three-step weighting from the original working paper (baseline).
- Evaluation: mean error and root-mean-square error against the true value, 95% interval coverage, effective sample size, computation time (recorded for the run environment), contribution breakdown, election-level cross-validation, and a published-table check example.

## Rebuild the post-stratification frame

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Caution

- `frame_v0` is a provisional version. The synthetic Korean joint distribution is approximated from six pairwise cross-tabulations, and some regional vote shares are filled from exit polls. The source of each value is marked in `frame_v0.html` and `data/frame_v0_checks.json`.
- The synthetic Korean data has no political-leaning variable. The past-vote layer is a value estimated from regional vote shares and exit polls.
- Do not publish figures built from this table as if they were actual poll results.

## Sources and licenses

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (report and tabulations CC BY 4.0)
- Character art: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Election figures: NocutNews, Digital Times, Money Today, Hankyung reports (2025-06); originals from the National Election Commission

---

<a id="zh"></a>

# 民调校正研究室（特别篇 X1）

这是一个仓库，讨论如何通过强烈支持者更多参与的民调，来推断整体选民的看法。
作者：安相善（M-Robo 公司 CEO）· AI 协助制作

| 文件 | 内容 |
|---|---|
| `index.html` | 首页（GitHub Pages） |
| `X1_poll_reweighting.html` | 解说页面 v2 — 校正方法五个步骤 + 背景文献 + 虚拟世界设定与合理性检验 + 方法比较结果 + 发布检查清单（单一 HTML） |
| `pollcal/` | 校正方法比较程序（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | 程序运行结果（7个情景 × 100次 × 方法7）。解说页面直接引用此文件 |
| `frame_v0.html` | 事后分层表 v0 结果页面（临时版） |
| `data/frame_v0_with_pastvote.csv` | 年龄6 × 性别2 × 地区17 × 2025总统选举上次投票5 = 1,020个格子 |
| `data/frame_v0_age_sex_prov_edu.csv` | 年龄6 × 性别2 × 地区17 × 学历4 = 816个格子 |
| `data/frame_v0_checks.json` | 误差、全国重现值、与出口民调对比、各地区来源标记、假设 |
| `data/kep_exitpoll_2025_age_sex.csv` | 方送三台出口民调的年龄、性别得票（报道数据） |
| `scripts/build_frame.py` | 制作事后分层表 |
| `scripts/region_2025.py` | 各地区得票与投票率（含来源标记，计划替换为选举委员会原始数据） |
| `scripts/make_poststrat_frame.py` | 用虚拟韩国人原始数据生成精确表（在电脑上运行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | 重新生成 `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | 解说页面配图制作说明书 |
| `docs/KG_00_registry_X1_additions.json` | 知识图谱登记册新增部分 |

## 语言

本系列可用韩文原版以及6种外语版本阅读。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言将保存在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，将自动跳转到对应语言版本。若通过译文地址访问，则直接打开该版本。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 立即查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 校正方法比较程序（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 所有设置集中在 `pollcal/config.py` 中，每个数值均标注依据（数据 / 校准 / 假设）。
- 比较方法：原始平均、事后分层、Raking（上次投票）、MRP（Laplace 近似贝叶斯）、XGBoost·LightGBM + 事后分层，以及原始 working paper 的三步加权公式（基准线）。
- 评估指标：与真值相比的平均误差与均方根误差、95%区间覆盖率、有效样本量、计算时间（记录运行环境）、贡献分解、按选举单位的交叉验证，以及公开结果表的检查示例。

## 重新制作事后分层表

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` 为临时版本。虚拟韩国人的联合分布由6个两两汇总表近似，部分地区得票以出口民调补充。各数值的来源标注于 `frame_v0.html` 与 `data/frame_v0_checks.json` 中。
- 虚拟韩国人数据中没有政治倾向变量。上次投票群体是根据地区得票与出口民调估算的数值。
- 请勿将依据本表得出的数字当作真实民调结果公布。

## 来源与许可

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（报告与汇总 CC BY 4.0）
- 角色插画：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 选举数据：NoCut News、Digital Times、Money Today、Hankyung 报道（2025-06），原始来源为中央选举管理委员会

---

<a id="ja"></a>

# 世論調査補正研究室（特別編 X1）

熱心な支持層がより多く答える世論調査で、有権者全体の考えを推定する方法を扱うリポジトリです。
文・安相善（株式会社M-Robo 代表）· AI補助で制作

| ファイル | 内容 |
|---|---|
| `index.html` | トップページ（GitHub Pages） |
| `X1_poll_reweighting.html` | 解説ページ v2 — 補正法5段階 + 背景文献 + 仮想世界の設定・現実性チェック + プログラム比較結果 + 公表チェックリスト（単一 HTML） |
| `pollcal/` | 補正法比較プログラム（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | プログラムの実行結果（7シナリオ × 100回 × 方法7）。解説ページがこのファイルをそのまま読み込む |
| `frame_v0.html` | 事後層化表 v0 の結果ページ（暫定版） |
| `data/frame_v0_with_pastvote.csv` | 年齢6 × 性別2 × 地域17 × 2025年大統領選の前回投票5 = 1,020セル |
| `data/frame_v0_age_sex_prov_edu.csv` | 年齢6 × 性別2 × 地域17 × 学歴4 = 816セル |
| `data/frame_v0_checks.json` | 合わせ込みの誤差、全国の再現値、出口調査との比較、地域別の出典表示、仮定 |
| `data/kep_exitpoll_2025_age_sex.csv` | 放送3社の出口調査による年齢・性別の得票（報道基準） |
| `scripts/build_frame.py` | 事後層化表の作り方 |
| `scripts/region_2025.py` | 地域別の得票・投票率（出典表示付き、選管の原データへの置き換え予定） |
| `scripts/make_poststrat_frame.py` | 仮想韓国人の原データから正確な表を作る（PCで実行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` の作り直し |
| `docs/IMG_X1_poll_reweighting.md` | 解説ページの画像制作仕様書 |
| `docs/KG_00_registry_X1_additions.json` | 知識グラフの登録簿への追加分 |

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 補正法比較プログラム（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 設定は `pollcal/config.py` の一か所にあり、値ごとに根拠（資料 / 合わせ込み / 仮定）を示しています。
- 比較する方法：単純平均、事後層化、レイキング（前回投票）、MRP（ラプラス近似のベイズ）、XGBoost・LightGBM + 事後層化、元のワーキングペーパーの3段階加重式（基準線）。
- 評価：真の値に対する平均誤差・二乗平均平方根誤差、95%区間の被覆率、有効標本数、計算時間（実行環境を記録）、寄与の分解、選挙単位の交差検証、公開結果表のチェック例。

## 事後層化表の作り直し

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` は暫定版です。仮想韓国人の結合分布は変数ペアごとの集計表6個で近似し、地域別得票の一部は出口調査で補完しました。各値の出典は `frame_v0.html` と `data/frame_v0_checks.json` に示しています。
- 仮想韓国人データには政治志向の変数がありません。前回投票層は、地域別得票と出口調査から推定した値です。
- この表で作った数値を、実際の世論調査結果として公表しないでください。

## 出典とライセンス

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（報告書・集計は CC BY 4.0）
- キャラクター画像：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 選挙の数値：ノーカットニュース・デジタルタイムズ・マネートゥデイ・韓国経済の報道（2025-06）、原典は中央選挙管理委員会

---

<a id="uz"></a>

# So‘rov tuzatish laboratoriyasi (maxsus son X1)

Faol qo‘llab-quvvatlovchilar ko‘proq javob beradigan so‘rovdan butun saylovchilar fikrini taxmin qilish usulini o‘rganadigan ombor.
Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari) · AI yordamida tayyorlangan

| Fayllar | Mazmun |
|---|---|
| `index.html` | Bosh sahifa (GitHub Pages) |
| `X1_poll_reweighting.html` | Sharh sahifasi v2 — tuzatish usulining besh bosqichi + ilmiy adabiyot + sun‘iy dunyo sozlamalari va realligini tekshirish + dasturlar taqqoslash natijalari + e‘lon qilish nazorat ro‘yxati (bitta HTML) |
| `pollcal/` | Tuzatish usullarini taqqoslash dasturi (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Dastur natijasi (7 ssenariy × 100 marta × 7 usul). Sharh sahifasi shu faylni o‘zgartirmasdan ko‘rsatadi |
| `frame_v0.html` | Post-stratifikatsiya jadvali v0 natija sahifasi (vaqtinchalik variant) |
| `data/frame_v0_with_pastvote.csv` | Yosh 6 × jins 2 × shahar/viloyat 17 × 2025 prezident saylovi oldingi saylov 5 = 1 020 katak |
| `data/frame_v0_age_sex_prov_edu.csv` | Yosh 6 × jins 2 × viloyat 17 × ta‘lim 4 = 816 katakcha |
| `data/frame_v0_checks.json` | Xato chegarasi, milliy takror qiymat, chiqish so‘rovi bilan solishtirish, viloyat manbalarining belgilari, taxminlar |
| `data/kep_exitpoll_2025_age_sex.csv` | KBS, MBC, SBS chiqish so‘rovi yosh va jins bo‘yicha ovozlari (e‘lon qilingan ma‘lumot) |
| `scripts/build_frame.py` | Post-stratifikatsiya jadvalini tuzish |
| `scripts/region_2025.py` | Viloyat bo‘yicha ovozlar va faollik (manbalar belgilari bilan, Saylov komissiyasining asl ma‘lumotlari bilan almashtiriladi) |
| `scripts/make_poststrat_frame.py` | Sun‘iy koreys aholisi asl ma‘lumotlaridan aniq jadval tuzish (kompyuterda ishga tushiriladi) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` ni qayta tuzish |
| `docs/IMG_X1_poll_reweighting.md` | Sharh sahifasi rasmlarini ishlab chiqarish spetsifikatsiyasi |
| `docs/KG_00_registry_X1_additions.json` | Bilim grafigi reyestriga qo‘shimchalar |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi variantda o‘qilishi mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi variantga o‘tiladi. Tarjima manzili orqali kirsangiz, shu holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, shu tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzatish usullarini taqqoslash dasturi (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Sozlamalar `pollcal/config.py` faylining bir joyida turadi, har bir qiymat asosi bilan (ma‘lumot / moslash / taxmin) belgilangan.
- Taqqoslanadigan usullar: xom o‘rtacha, post-stratifikatsiya, raking (o‘tgan ovoz), MRP (Laplas yaqinlashuvi bilan Bayes), XGBoost·LightGBM + post-stratifikatsiya, asl working paper dagi uch bosqichli og‘irlash formulasi (asos chizig‘i).
- Baholash: haqiqiy qiymatdan o‘rtacha xato va o‘rtacha kvadrat xato, 95% oraliq qamrovi, samarali hajm, hisoblash vaqti (muhit yozib olinadi), hissa taqsimoti, saylov birligi bo‘yicha o‘zaro tekshiruv, ochiq natijalar jadvalini tekshirish misoli.

## Post-stratifikatsiya jadvalini qayta tuzish

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Ogohlantirish

- `frame_v0` vaqtinchalik variant. Sun‘iy koreys aholisi birikma taqsimoti 6 ta juftlik jadvali bilan taxminiy tiklangan, viloyat ovozlarining bir qismi chiqish so‘rovi bilan to‘ldirilgan. Har bir qiymatning manbasi `frame_v0.html` va `data/frame_v0_checks.json` da ko‘rsatilgan.
- Sun‘iy koreys aholisi ma‘lumotlarida siyosiy moyillik o‘zgaruvchisi yo‘q. O‘tgan ovoz qatlamlari viloyat bo‘yicha ovozlar va chiqish so‘rovi orqali taxmin qilingan qiymatlar.
- Bu jadval bilan olingan raqamlarni haqiqiy so‘rov natijasi sifatida e‘lon qilmang.

## Manbalar va litsenziya

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (hisobot va yig‘indilar CC BY 4.0)
- Personaj rasmlari: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Saylov raqamlari: Nocut News, Digital Times, Money Today, Hankyung xabarlari (2025-06), asl manba — Markaziy saylov komissiyasi

---

<a id="ru"></a>

# Лаборатория взвешивания опросов (спецвыпуск X1)

Репозиторий о том, как по опросу, где охотнее отвечают сторонники крайних взглядов, оценить мнение всех избирателей.
Автор: Ahn Sangsun (генеральный директор M-Robo) · создано с помощью ИИ

| Файлы | Содержание |
|---|---|
| `index.html` | Первая страница (GitHub Pages) |
| `X1_poll_reweighting.html` | Страница-пояснение v2 — пять шагов взвешивания + литература + настройка выдуманного мира и проверка правдоподобия + результаты сравнения программ + чек-лист публикации (один HTML) |
| `pollcal/` | Программа сравнения методов взвешивания (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Результаты программы (7 сценариев × 100 повторов × 7 методов). Страница-пояснение берёт этот файл как есть |
| `frame_v0.html` | Страница результатов таблицы постратификации v0 (черновик) |
| `data/frame_v0_with_pastvote.csv` | Возраст 6 × пол 2 × регион 17 × итоги прошлых выборов 2025 года 5 = 1 020 ячеек |
| `data/frame_v0_age_sex_prov_edu.csv` | Возраст 6 × пол 2 × регион 17 × образование 4 = 816 ячеек |
| `data/frame_v0_checks.json` | Ошибка подгонки, воспроизведение итогов по стране, сравнение с экзит-полом, отметки источников по регионам, допущения |
| `data/kep_exitpoll_2025_age_sex.csv` | Экзит-пол трёх телеканалов по возрасту и полу (по публикациям СМИ) |
| `scripts/build_frame.py` | Как построить таблицу постратификации |
| `scripts/region_2025.py` | Голоса и явка по регионам (с отметками источников, будут заменены данными ЦИК) |
| `scripts/make_poststrat_frame.py` | Точная таблица из исходных данных синтетических корейцев (запускается на ПК) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Пересоздание `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Спецификация изображений для страницы-пояснения |
| `docs/KG_00_registry_X1_additions.json` | Дополнения реестра графа знаний |

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы будете перенаправлены на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть нужный язык сразу, добавьте в конец адреса `?lang=en` (или другой код).
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Программа сравнения методов взвешивания (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Настройки находятся в одном месте, `pollcal/config.py`, и у каждого значения указано основание (данные / подгонка / допущение).
- Сравниваемые методы: сырое среднее, постратификация, рейкинг (по прошлому голосованию), MRP (байесовское с аппроксимацией Лапласа), XGBoost·LightGBM + постратификация и трёхшаговая формула из исходной рабочей статьи (базовая линия).
- Оценка: средняя ошибка и среднеквадратичная ошибка относительно истинного значения, доля попаданий в 95% интервал, эффективный размер выборки, время расчёта (с записью среды выполнения), разложение вклада, перекрёстная проверка по выборам, пример проверки опубликованных таблиц.

## Пересоздание таблицы постратификации

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Внимание

- `frame_v0` — черновик. Совместное распределение синтетических корейцев приближено по шести таблицам попарных связей, а часть голосов по регионам дополнена экзит-полом. Источник каждого значения указан в `frame_v0.html` и `data/frame_v0_checks.json`.
- В данных синтетических корейцев нет переменной политических предпочтений. Слой прошлого голосования — оценка по результатам по регионам и экзит-полу.
- Не публикуйте цифры, полученные по этой таблице, как настоящие результаты опроса.

## Источники и лицензии

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (отчёт и сводные таблицы CC BY 4.0)
- Изображения персонажей: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Данные выборов: публикации Nocut News, Digital Times, Money Today, Hankyung (июнь 2025), первоисточник — Центральная избирательная комиссия

---

<a id="vi"></a>

# Phòng thí nghiệm hiệu chỉnh khảo sát ý kiến (Số đặc biệt X1)

Kho lưu trữ về cách ước lượng quan điểm của toàn bộ cử tri từ khảo sát mà người ủng hộ mạnh trả lời nhiều hơn.
Ahn Sangsun (Giám đốc điều hành M-Robo) · Có sự hỗ trợ của AI

| Tệp | Nội dung |
|---|---|
| `index.html` | Trang chủ (GitHub Pages) |
| `X1_poll_reweighting.html` | Trang giải thích v2 — năm bước hiệu chỉnh + tài liệu nền + thiết lập thế giới giả lập và kiểm tra tính thực tế + kết quả so sánh chương trình + bảng kiểm trước khi công bố (một HTML) |
| `pollcal/` | Chương trình so sánh phương pháp hiệu chỉnh (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Kết quả chạy chương trình (7 kịch bản × 100 lần × 7 phương pháp). Trang giải thích nhúng nguyên file này |
| `frame_v0.html` | Trang kết quả bảng hậu phân tầng v0 (bản tạm thời) |
| `data/frame_v0_with_pastvote.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × bầu cử tổng thống 2025 5 = 1.020 ô |
| `data/frame_v0_age_sex_prov_edu.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × học vấn 4 = 816 ô |
| `data/frame_v0_checks.json` | Sai số đo lường, tái tạo toàn quốc, so với khảo sát đầu ra, ký hiệu nguồn theo tỉnh/thành, các giả định |
| `data/kep_exitpoll_2025_age_sex.csv` | Số phiếu theo tuổi·giới của khảo sát đầu ra KBS·MBC·SBS (theo báo chí) |
| `scripts/build_frame.py` | Làm bảng hậu phân tầng |
| `scripts/region_2025.py` | Số phiếu và tỷ lệ đi bầu theo tỉnh/thành (có ký hiệu nguồn, dự kiến thay bằng số liệu gốc của Ủy ban Bầu cử) |
| `scripts/make_poststrat_frame.py` | Tạo bảng chính xác từ dữ liệu gốc cử tri giả lập (chạy trên máy tính cá nhân) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Dựng lại `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Bản đặc tả hình ảnh trang giải thích |
| `docs/KG_00_registry_X1_additions.json` | Phần bổ sung vào sổ đăng ký đồ thị tri thức |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong ô 🌐 ngôn ngữ ở menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` (ví dụ) vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Chương trình so sánh phương pháp hiệu chỉnh (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Cấu hình nằm trong một file `pollcal/config.py`, mỗi giá trị đều ghi rõ căn cứ (dữ liệu / tự chỉnh / giả định).
- Các phương pháp so sánh: trung bình thô, hậu phân tầng, raking (bầu cử trước), MRP (xấp xỉ Laplace Bayes), XGBoost·LightGBM + hậu phân tầng, và công thức trọng số ba bước của working paper gốc (mốc so sánh).
- Đánh giá: sai số trung bình và căn bậc hai sai số bình phương so với giá trị thật, tỷ lệ khoảng tin cậy 95% chứa giá trị thật, cỡ mẫu hiệu dụng, thời gian tính (ghi lại môi trường chạy), phân rã đóng góp, kiểm định chéo theo cuộc bầu cử, ví dụ kiểm tra bảng kết quả công khai.

## Làm lại bảng hậu phân tầng

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Lưu ý

- `frame_v0` là bản tạm thời. Phân bố kết hợp cử tri giả lập được xấp xỉ bằng 6 bảng tổng hợp cặp biến, và một phần số phiếu theo tỉnh/thành được bổ sung từ khảo sát đầu ra. Nguồn của từng giá trị được ghi trong `frame_v0.html` và `data/frame_v0_checks.json`.
- Dữ liệu cử tri giả lập không có biến xu hướng chính trị. Lớp bầu cử trước là giá trị ước tính từ số phiếu theo tỉnh/thành và khảo sát đầu ra.
- Đừng công bố các con số tạo từ bảng này như kết quả khảo sát ý kiến thực.

## Nguồn và giấy phép

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (báo cáo·tổng hợp CC BY 4.0)
- Hình nhân vật: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Số liệu bầu cử: báo chí NoCut News, Digital Times, Money Today, Hankyung (2025-06); nguồn gốc là Ủy ban Bầu cử Trung ương

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 民调校正研究室（特别篇 X1）

这是一个仓库，讨论如何通过强烈支持者更多参与的民调，来推断整体选民的看法。
作者：安相善（M-Robo 公司 CEO）· AI 协助制作

| 文件 | 内容 |
|---|---|
| `index.html` | 首页（GitHub Pages） |
| `X1_poll_reweighting.html` | 解说页面 v2 — 校正方法五个步骤 + 背景文献 + 虚拟世界设定与合理性检验 + 方法比较结果 + 发布检查清单（单一 HTML） |
| `pollcal/` | 校正方法比较程序（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | 程序运行结果（7个情景 × 100次 × 方法7）。解说页面直接引用此文件 |
| `frame_v0.html` | 事后分层表 v0 结果页面（临时版） |
| `data/frame_v0_with_pastvote.csv` | 年龄6 × 性别2 × 地区17 × 2025总统选举上次投票5 = 1,020个格子 |
| `data/frame_v0_age_sex_prov_edu.csv` | 年龄6 × 性别2 × 地区17 × 学历4 = 816个格子 |
| `data/frame_v0_checks.json` | 误差、全国重现值、与出口民调对比、各地区来源标记、假设 |
| `data/kep_exitpoll_2025_age_sex.csv` | 方送三台出口民调的年龄、性别得票（报道数据） |
| `scripts/build_frame.py` | 制作事后分层表 |
| `scripts/region_2025.py` | 各地区得票与投票率（含来源标记，计划替换为选举委员会原始数据） |
| `scripts/make_poststrat_frame.py` | 用虚拟韩国人原始数据生成精确表（在电脑上运行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | 重新生成 `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | 解说页面配图制作说明书 |
| `docs/KG_00_registry_X1_additions.json` | 知识图谱登记册新增部分 |

## 语言

本系列可用韩文原版以及6种外语版本阅读。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言将保存在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，将自动跳转到对应语言版本。若通过译文地址访问，则直接打开该版本。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 立即查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 校正方法比较程序（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 所有设置集中在 `pollcal/config.py` 中，每个数值均标注依据（数据 / 校准 / 假设）。
- 比较方法：原始平均、事后分层、Raking（上次投票）、MRP（Laplace 近似贝叶斯）、XGBoost·LightGBM + 事后分层，以及原始 working paper 的三步加权公式（基准线）。
- 评估指标：与真值相比的平均误差与均方根误差、95%区间覆盖率、有效样本量、计算时间（记录运行环境）、贡献分解、按选举单位的交叉验证，以及公开结果表的检查示例。

## 重新制作事后分层表

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` 为临时版本。虚拟韩国人的联合分布由6个两两汇总表近似，部分地区得票以出口民调补充。各数值的来源标注于 `frame_v0.html` 与 `data/frame_v0_checks.json` 中。
- 虚拟韩国人数据中没有政治倾向变量。上次投票群体是根据地区得票与出口民调估算的数值。
- 请勿将依据本表得出的数字当作真实民调结果公布。

## 来源与许可

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（报告与汇总 CC BY 4.0）
- 角色插画：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 选举数据：NoCut News、Digital Times、Money Today、Hankyung 报道（2025-06），原始来源为中央选举管理委员会

---

<a id="en"></a>

# Poll Reweighting Lab (Special Edition X1)

A repository on estimating the opinions of the whole electorate from polls where strongly partisan supporters respond more often.
By Ahn Sangsun (CEO, M-Robo Inc.) · AI-assisted production

| Files | Content |
|---|---|
| `index.html` | Front page (GitHub Pages) |
| `X1_poll_reweighting.html` | Explainer page v2 — five correction steps + background literature + synthetic-world setup and realism checks + program comparison results + publication checklist (single HTML) |
| `pollcal/` | Correction method comparison program (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Program output (7 scenarios × 100 runs × 7 methods). The explainer page embeds this file directly |
| `frame_v0.html` | Post-stratification frame v0 results page (provisional) |
| `data/frame_v0_with_pastvote.csv` | Age 6 × Sex 2 × Province 17 × 2025 presidential election last vote 5 = 1,020 cells |
| `data/frame_v0_age_sex_prov_edu.csv` | Age 6 × sex 2 × region 17 × education 4 = 816 cells |
| `data/frame_v0_checks.json` | Calibration error, national reproduction value, comparison with exit poll, per-region source marks, assumptions |
| `data/kep_exitpoll_2025_age_sex.csv` | Exit poll age and sex vote shares from the three broadcasters (as reported) |
| `scripts/build_frame.py` | Building the post-stratification frame |
| `scripts/region_2025.py` | Regional vote shares and turnout (with source marks; to be replaced with NEC source) |
| `scripts/make_poststrat_frame.py` | Build an exact frame from the synthetic Korean microdata (run on PC) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Rebuild `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Specification for producing the explainer page images |
| `docs/KG_00_registry_X1_additions.json` | Additions to the knowledge graph registry |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector at the top of the menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first open a Korean page, if your browser language is supported, you are moved to that language edition. If you open a translated address, it opens as-is.
- Append `?lang=en` or similar to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Correction method comparison program (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Settings live in one place, `pollcal/config.py`, and each value is marked with its basis (source / calibration / assumption).
- Methods compared: raw mean, post-stratification, raking (past vote), MRP (Laplace-approximate Bayes), XGBoost/LightGBM + post-stratification, and the three-step weighting from the original working paper (baseline).
- Evaluation: mean error and root-mean-square error against the true value, 95% interval coverage, effective sample size, computation time (recorded for the run environment), contribution breakdown, election-level cross-validation, and a published-table check example.

## Rebuild the post-stratification frame

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Caution

- `frame_v0` is a provisional version. The synthetic Korean joint distribution is approximated from six pairwise cross-tabulations, and some regional vote shares are filled from exit polls. The source of each value is marked in `frame_v0.html` and `data/frame_v0_checks.json`.
- The synthetic Korean data has no political-leaning variable. The past-vote layer is a value estimated from regional vote shares and exit polls.
- Do not publish figures built from this table as if they were actual poll results.

## Sources and licenses

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (report and tabulations CC BY 4.0)
- Character art: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Election figures: NocutNews, Digital Times, Money Today, Hankyung reports (2025-06); originals from the National Election Commission

---

<a id="zh"></a>

# 民调校正研究室（特别篇 X1）

这是一个仓库，讨论如何通过强烈支持者更多参与的民调，来推断整体选民的看法。
作者：安相善（M-Robo 公司 CEO）· AI 协助制作

| 文件 | 内容 |
|---|---|
| `index.html` | 首页（GitHub Pages） |
| `X1_poll_reweighting.html` | 解说页面 v2 — 校正方法五个步骤 + 背景文献 + 虚拟世界设定与合理性检验 + 方法比较结果 + 发布检查清单（单一 HTML） |
| `pollcal/` | 校正方法比较程序（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | 程序运行结果（7个情景 × 100次 × 方法7）。解说页面直接引用此文件 |
| `frame_v0.html` | 事后分层表 v0 结果页面（临时版） |
| `data/frame_v0_with_pastvote.csv` | 年龄6 × 性别2 × 地区17 × 2025总统选举上次投票5 = 1,020个格子 |
| `data/frame_v0_age_sex_prov_edu.csv` | 年龄6 × 性别2 × 地区17 × 学历4 = 816个格子 |
| `data/frame_v0_checks.json` | 误差、全国重现值、与出口民调对比、各地区来源标记、假设 |
| `data/kep_exitpoll_2025_age_sex.csv` | 方送三台出口民调的年龄、性别得票（报道数据） |
| `scripts/build_frame.py` | 制作事后分层表 |
| `scripts/region_2025.py` | 各地区得票与投票率（含来源标记，计划替换为选举委员会原始数据） |
| `scripts/make_poststrat_frame.py` | 用虚拟韩国人原始数据生成精确表（在电脑上运行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | 重新生成 `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | 解说页面配图制作说明书 |
| `docs/KG_00_registry_X1_additions.json` | 知识图谱登记册新增部分 |

## 语言

本系列可用韩文原版以及6种外语版本阅读。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言将保存在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，将自动跳转到对应语言版本。若通过译文地址访问，则直接打开该版本。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 立即查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 校正方法比较程序（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 所有设置集中在 `pollcal/config.py` 中，每个数值均标注依据（数据 / 校准 / 假设）。
- 比较方法：原始平均、事后分层、Raking（上次投票）、MRP（Laplace 近似贝叶斯）、XGBoost·LightGBM + 事后分层，以及原始 working paper 的三步加权公式（基准线）。
- 评估指标：与真值相比的平均误差与均方根误差、95%区间覆盖率、有效样本量、计算时间（记录运行环境）、贡献分解、按选举单位的交叉验证，以及公开结果表的检查示例。

## 重新制作事后分层表

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` 为临时版本。虚拟韩国人的联合分布由6个两两汇总表近似，部分地区得票以出口民调补充。各数值的来源标注于 `frame_v0.html` 与 `data/frame_v0_checks.json` 中。
- 虚拟韩国人数据中没有政治倾向变量。上次投票群体是根据地区得票与出口民调估算的数值。
- 请勿将依据本表得出的数字当作真实民调结果公布。

## 来源与许可

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（报告与汇总 CC BY 4.0）
- 角色插画：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 选举数据：NoCut News、Digital Times、Money Today、Hankyung 报道（2025-06），原始来源为中央选举管理委员会

---

<a id="ja"></a>

# 世論調査補正研究室（特別編 X1）

熱心な支持層がより多く答える世論調査で、有権者全体の考えを推定する方法を扱うリポジトリです。
文・安相善（株式会社M-Robo 代表）· AI補助で制作

| ファイル | 内容 |
|---|---|
| `index.html` | トップページ（GitHub Pages） |
| `X1_poll_reweighting.html` | 解説ページ v2 — 補正法5段階 + 背景文献 + 仮想世界の設定・現実性チェック + プログラム比較結果 + 公表チェックリスト（単一 HTML） |
| `pollcal/` | 補正法比較プログラム（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | プログラムの実行結果（7シナリオ × 100回 × 方法7）。解説ページがこのファイルをそのまま読み込む |
| `frame_v0.html` | 事後層化表 v0 の結果ページ（暫定版） |
| `data/frame_v0_with_pastvote.csv` | 年齢6 × 性別2 × 地域17 × 2025年大統領選の前回投票5 = 1,020セル |
| `data/frame_v0_age_sex_prov_edu.csv` | 年齢6 × 性別2 × 地域17 × 学歴4 = 816セル |
| `data/frame_v0_checks.json` | 合わせ込みの誤差、全国の再現値、出口調査との比較、地域別の出典表示、仮定 |
| `data/kep_exitpoll_2025_age_sex.csv` | 放送3社の出口調査による年齢・性別の得票（報道基準） |
| `scripts/build_frame.py` | 事後層化表の作り方 |
| `scripts/region_2025.py` | 地域別の得票・投票率（出典表示付き、選管の原データへの置き換え予定） |
| `scripts/make_poststrat_frame.py` | 仮想韓国人の原データから正確な表を作る（PCで実行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` の作り直し |
| `docs/IMG_X1_poll_reweighting.md` | 解説ページの画像制作仕様書 |
| `docs/KG_00_registry_X1_additions.json` | 知識グラフの登録簿への追加分 |

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 補正法比較プログラム（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 設定は `pollcal/config.py` の一か所にあり、値ごとに根拠（資料 / 合わせ込み / 仮定）を示しています。
- 比較する方法：単純平均、事後層化、レイキング（前回投票）、MRP（ラプラス近似のベイズ）、XGBoost・LightGBM + 事後層化、元のワーキングペーパーの3段階加重式（基準線）。
- 評価：真の値に対する平均誤差・二乗平均平方根誤差、95%区間の被覆率、有効標本数、計算時間（実行環境を記録）、寄与の分解、選挙単位の交差検証、公開結果表のチェック例。

## 事後層化表の作り直し

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` は暫定版です。仮想韓国人の結合分布は変数ペアごとの集計表6個で近似し、地域別得票の一部は出口調査で補完しました。各値の出典は `frame_v0.html` と `data/frame_v0_checks.json` に示しています。
- 仮想韓国人データには政治志向の変数がありません。前回投票層は、地域別得票と出口調査から推定した値です。
- この表で作った数値を、実際の世論調査結果として公表しないでください。

## 出典とライセンス

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（報告書・集計は CC BY 4.0）
- キャラクター画像：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 選挙の数値：ノーカットニュース・デジタルタイムズ・マネートゥデイ・韓国経済の報道（2025-06）、原典は中央選挙管理委員会

---

<a id="uz"></a>

# So‘rov tuzatish laboratoriyasi (maxsus son X1)

Faol qo‘llab-quvvatlovchilar ko‘proq javob beradigan so‘rovdan butun saylovchilar fikrini taxmin qilish usulini o‘rganadigan ombor.
Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari) · AI yordamida tayyorlangan

| Fayllar | Mazmun |
|---|---|
| `index.html` | Bosh sahifa (GitHub Pages) |
| `X1_poll_reweighting.html` | Sharh sahifasi v2 — tuzatish usulining besh bosqichi + ilmiy adabiyot + sun‘iy dunyo sozlamalari va realligini tekshirish + dasturlar taqqoslash natijalari + e‘lon qilish nazorat ro‘yxati (bitta HTML) |
| `pollcal/` | Tuzatish usullarini taqqoslash dasturi (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Dastur natijasi (7 ssenariy × 100 marta × 7 usul). Sharh sahifasi shu faylni o‘zgartirmasdan ko‘rsatadi |
| `frame_v0.html` | Post-stratifikatsiya jadvali v0 natija sahifasi (vaqtinchalik variant) |
| `data/frame_v0_with_pastvote.csv` | Yosh 6 × jins 2 × shahar/viloyat 17 × 2025 prezident saylovi oldingi saylov 5 = 1 020 katak |
| `data/frame_v0_age_sex_prov_edu.csv` | Yosh 6 × jins 2 × viloyat 17 × ta‘lim 4 = 816 katakcha |
| `data/frame_v0_checks.json` | Xato chegarasi, milliy takror qiymat, chiqish so‘rovi bilan solishtirish, viloyat manbalarining belgilari, taxminlar |
| `data/kep_exitpoll_2025_age_sex.csv` | KBS, MBC, SBS chiqish so‘rovi yosh va jins bo‘yicha ovozlari (e‘lon qilingan ma‘lumot) |
| `scripts/build_frame.py` | Post-stratifikatsiya jadvalini tuzish |
| `scripts/region_2025.py` | Viloyat bo‘yicha ovozlar va faollik (manbalar belgilari bilan, Saylov komissiyasining asl ma‘lumotlari bilan almashtiriladi) |
| `scripts/make_poststrat_frame.py` | Sun‘iy koreys aholisi asl ma‘lumotlaridan aniq jadval tuzish (kompyuterda ishga tushiriladi) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` ni qayta tuzish |
| `docs/IMG_X1_poll_reweighting.md` | Sharh sahifasi rasmlarini ishlab chiqarish spetsifikatsiyasi |
| `docs/KG_00_registry_X1_additions.json` | Bilim grafigi reyestriga qo‘shimchalar |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi variantda o‘qilishi mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi variantga o‘tiladi. Tarjima manzili orqali kirsangiz, shu holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, shu tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzatish usullarini taqqoslash dasturi (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Sozlamalar `pollcal/config.py` faylining bir joyida turadi, har bir qiymat asosi bilan (ma‘lumot / moslash / taxmin) belgilangan.
- Taqqoslanadigan usullar: xom o‘rtacha, post-stratifikatsiya, raking (o‘tgan ovoz), MRP (Laplas yaqinlashuvi bilan Bayes), XGBoost·LightGBM + post-stratifikatsiya, asl working paper dagi uch bosqichli og‘irlash formulasi (asos chizig‘i).
- Baholash: haqiqiy qiymatdan o‘rtacha xato va o‘rtacha kvadrat xato, 95% oraliq qamrovi, samarali hajm, hisoblash vaqti (muhit yozib olinadi), hissa taqsimoti, saylov birligi bo‘yicha o‘zaro tekshiruv, ochiq natijalar jadvalini tekshirish misoli.

## Post-stratifikatsiya jadvalini qayta tuzish

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Ogohlantirish

- `frame_v0` vaqtinchalik variant. Sun‘iy koreys aholisi birikma taqsimoti 6 ta juftlik jadvali bilan taxminiy tiklangan, viloyat ovozlarining bir qismi chiqish so‘rovi bilan to‘ldirilgan. Har bir qiymatning manbasi `frame_v0.html` va `data/frame_v0_checks.json` da ko‘rsatilgan.
- Sun‘iy koreys aholisi ma‘lumotlarida siyosiy moyillik o‘zgaruvchisi yo‘q. O‘tgan ovoz qatlamlari viloyat bo‘yicha ovozlar va chiqish so‘rovi orqali taxmin qilingan qiymatlar.
- Bu jadval bilan olingan raqamlarni haqiqiy so‘rov natijasi sifatida e‘lon qilmang.

## Manbalar va litsenziya

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (hisobot va yig‘indilar CC BY 4.0)
- Personaj rasmlari: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Saylov raqamlari: Nocut News, Digital Times, Money Today, Hankyung xabarlari (2025-06), asl manba — Markaziy saylov komissiyasi

---

<a id="ru"></a>

# Лаборатория взвешивания опросов (спецвыпуск X1)

Репозиторий о том, как по опросу, где охотнее отвечают сторонники крайних взглядов, оценить мнение всех избирателей.
Автор: Ahn Sangsun (генеральный директор M-Robo) · создано с помощью ИИ

| Файлы | Содержание |
|---|---|
| `index.html` | Первая страница (GitHub Pages) |
| `X1_poll_reweighting.html` | Страница-пояснение v2 — пять шагов взвешивания + литература + настройка выдуманного мира и проверка правдоподобия + результаты сравнения программ + чек-лист публикации (один HTML) |
| `pollcal/` | Программа сравнения методов взвешивания (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Результаты программы (7 сценариев × 100 повторов × 7 методов). Страница-пояснение берёт этот файл как есть |
| `frame_v0.html` | Страница результатов таблицы постратификации v0 (черновик) |
| `data/frame_v0_with_pastvote.csv` | Возраст 6 × пол 2 × регион 17 × итоги прошлых выборов 2025 года 5 = 1 020 ячеек |
| `data/frame_v0_age_sex_prov_edu.csv` | Возраст 6 × пол 2 × регион 17 × образование 4 = 816 ячеек |
| `data/frame_v0_checks.json` | Ошибка подгонки, воспроизведение итогов по стране, сравнение с экзит-полом, отметки источников по регионам, допущения |
| `data/kep_exitpoll_2025_age_sex.csv` | Экзит-пол трёх телеканалов по возрасту и полу (по публикациям СМИ) |
| `scripts/build_frame.py` | Как построить таблицу постратификации |
| `scripts/region_2025.py` | Голоса и явка по регионам (с отметками источников, будут заменены данными ЦИК) |
| `scripts/make_poststrat_frame.py` | Точная таблица из исходных данных синтетических корейцев (запускается на ПК) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Пересоздание `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Спецификация изображений для страницы-пояснения |
| `docs/KG_00_registry_X1_additions.json` | Дополнения реестра графа знаний |

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы будете перенаправлены на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть нужный язык сразу, добавьте в конец адреса `?lang=en` (или другой код).
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Программа сравнения методов взвешивания (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Настройки находятся в одном месте, `pollcal/config.py`, и у каждого значения указано основание (данные / подгонка / допущение).
- Сравниваемые методы: сырое среднее, постратификация, рейкинг (по прошлому голосованию), MRP (байесовское с аппроксимацией Лапласа), XGBoost·LightGBM + постратификация и трёхшаговая формула из исходной рабочей статьи (базовая линия).
- Оценка: средняя ошибка и среднеквадратичная ошибка относительно истинного значения, доля попаданий в 95% интервал, эффективный размер выборки, время расчёта (с записью среды выполнения), разложение вклада, перекрёстная проверка по выборам, пример проверки опубликованных таблиц.

## Пересоздание таблицы постратификации

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Внимание

- `frame_v0` — черновик. Совместное распределение синтетических корейцев приближено по шести таблицам попарных связей, а часть голосов по регионам дополнена экзит-полом. Источник каждого значения указан в `frame_v0.html` и `data/frame_v0_checks.json`.
- В данных синтетических корейцев нет переменной политических предпочтений. Слой прошлого голосования — оценка по результатам по регионам и экзит-полу.
- Не публикуйте цифры, полученные по этой таблице, как настоящие результаты опроса.

## Источники и лицензии

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (отчёт и сводные таблицы CC BY 4.0)
- Изображения персонажей: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Данные выборов: публикации Nocut News, Digital Times, Money Today, Hankyung (июнь 2025), первоисточник — Центральная избирательная комиссия

---

<a id="vi"></a>

# Phòng thí nghiệm hiệu chỉnh khảo sát ý kiến (Số đặc biệt X1)

Kho lưu trữ về cách ước lượng quan điểm của toàn bộ cử tri từ khảo sát mà người ủng hộ mạnh trả lời nhiều hơn.
Ahn Sangsun (Giám đốc điều hành M-Robo) · Có sự hỗ trợ của AI

| Tệp | Nội dung |
|---|---|
| `index.html` | Trang chủ (GitHub Pages) |
| `X1_poll_reweighting.html` | Trang giải thích v2 — năm bước hiệu chỉnh + tài liệu nền + thiết lập thế giới giả lập và kiểm tra tính thực tế + kết quả so sánh chương trình + bảng kiểm trước khi công bố (một HTML) |
| `pollcal/` | Chương trình so sánh phương pháp hiệu chỉnh (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Kết quả chạy chương trình (7 kịch bản × 100 lần × 7 phương pháp). Trang giải thích nhúng nguyên file này |
| `frame_v0.html` | Trang kết quả bảng hậu phân tầng v0 (bản tạm thời) |
| `data/frame_v0_with_pastvote.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × bầu cử tổng thống 2025 5 = 1.020 ô |
| `data/frame_v0_age_sex_prov_edu.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × học vấn 4 = 816 ô |
| `data/frame_v0_checks.json` | Sai số đo lường, tái tạo toàn quốc, so với khảo sát đầu ra, ký hiệu nguồn theo tỉnh/thành, các giả định |
| `data/kep_exitpoll_2025_age_sex.csv` | Số phiếu theo tuổi·giới của khảo sát đầu ra KBS·MBC·SBS (theo báo chí) |
| `scripts/build_frame.py` | Làm bảng hậu phân tầng |
| `scripts/region_2025.py` | Số phiếu và tỷ lệ đi bầu theo tỉnh/thành (có ký hiệu nguồn, dự kiến thay bằng số liệu gốc của Ủy ban Bầu cử) |
| `scripts/make_poststrat_frame.py` | Tạo bảng chính xác từ dữ liệu gốc cử tri giả lập (chạy trên máy tính cá nhân) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Dựng lại `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Bản đặc tả hình ảnh trang giải thích |
| `docs/KG_00_registry_X1_additions.json` | Phần bổ sung vào sổ đăng ký đồ thị tri thức |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong ô 🌐 ngôn ngữ ở menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` (ví dụ) vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Chương trình so sánh phương pháp hiệu chỉnh (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Cấu hình nằm trong một file `pollcal/config.py`, mỗi giá trị đều ghi rõ căn cứ (dữ liệu / tự chỉnh / giả định).
- Các phương pháp so sánh: trung bình thô, hậu phân tầng, raking (bầu cử trước), MRP (xấp xỉ Laplace Bayes), XGBoost·LightGBM + hậu phân tầng, và công thức trọng số ba bước của working paper gốc (mốc so sánh).
- Đánh giá: sai số trung bình và căn bậc hai sai số bình phương so với giá trị thật, tỷ lệ khoảng tin cậy 95% chứa giá trị thật, cỡ mẫu hiệu dụng, thời gian tính (ghi lại môi trường chạy), phân rã đóng góp, kiểm định chéo theo cuộc bầu cử, ví dụ kiểm tra bảng kết quả công khai.

## Làm lại bảng hậu phân tầng

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Lưu ý

- `frame_v0` là bản tạm thời. Phân bố kết hợp cử tri giả lập được xấp xỉ bằng 6 bảng tổng hợp cặp biến, và một phần số phiếu theo tỉnh/thành được bổ sung từ khảo sát đầu ra. Nguồn của từng giá trị được ghi trong `frame_v0.html` và `data/frame_v0_checks.json`.
- Dữ liệu cử tri giả lập không có biến xu hướng chính trị. Lớp bầu cử trước là giá trị ước tính từ số phiếu theo tỉnh/thành và khảo sát đầu ra.
- Đừng công bố các con số tạo từ bảng này như kết quả khảo sát ý kiến thực.

## Nguồn và giấy phép

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (báo cáo·tổng hợp CC BY 4.0)
- Hình nhân vật: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Số liệu bầu cử: báo chí NoCut News, Digital Times, Money Today, Hankyung (2025-06); nguồn gốc là Ủy ban Bầu cử Trung ương

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 世論調査補正研究室（特別編 X1）

熱心な支持層がより多く答える世論調査で、有権者全体の考えを推定する方法を扱うリポジトリです。
文・安相善（株式会社M-Robo 代表）· AI補助で制作

| ファイル | 内容 |
|---|---|
| `index.html` | トップページ（GitHub Pages） |
| `X1_poll_reweighting.html` | 解説ページ v2 — 補正法5段階 + 背景文献 + 仮想世界の設定・現実性チェック + プログラム比較結果 + 公表チェックリスト（単一 HTML） |
| `pollcal/` | 補正法比較プログラム（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | プログラムの実行結果（7シナリオ × 100回 × 方法7）。解説ページがこのファイルをそのまま読み込む |
| `frame_v0.html` | 事後層化表 v0 の結果ページ（暫定版） |
| `data/frame_v0_with_pastvote.csv` | 年齢6 × 性別2 × 地域17 × 2025年大統領選の前回投票5 = 1,020セル |
| `data/frame_v0_age_sex_prov_edu.csv` | 年齢6 × 性別2 × 地域17 × 学歴4 = 816セル |
| `data/frame_v0_checks.json` | 合わせ込みの誤差、全国の再現値、出口調査との比較、地域別の出典表示、仮定 |
| `data/kep_exitpoll_2025_age_sex.csv` | 放送3社の出口調査による年齢・性別の得票（報道基準） |
| `scripts/build_frame.py` | 事後層化表の作り方 |
| `scripts/region_2025.py` | 地域別の得票・投票率（出典表示付き、選管の原データへの置き換え予定） |
| `scripts/make_poststrat_frame.py` | 仮想韓国人の原データから正確な表を作る（PCで実行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` の作り直し |
| `docs/IMG_X1_poll_reweighting.md` | 解説ページの画像制作仕様書 |
| `docs/KG_00_registry_X1_additions.json` | 知識グラフの登録簿への追加分 |

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 補正法比較プログラム（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 設定は `pollcal/config.py` の一か所にあり、値ごとに根拠（資料 / 合わせ込み / 仮定）を示しています。
- 比較する方法：単純平均、事後層化、レイキング（前回投票）、MRP（ラプラス近似のベイズ）、XGBoost・LightGBM + 事後層化、元のワーキングペーパーの3段階加重式（基準線）。
- 評価：真の値に対する平均誤差・二乗平均平方根誤差、95%区間の被覆率、有効標本数、計算時間（実行環境を記録）、寄与の分解、選挙単位の交差検証、公開結果表のチェック例。

## 事後層化表の作り直し

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` は暫定版です。仮想韓国人の結合分布は変数ペアごとの集計表6個で近似し、地域別得票の一部は出口調査で補完しました。各値の出典は `frame_v0.html` と `data/frame_v0_checks.json` に示しています。
- 仮想韓国人データには政治志向の変数がありません。前回投票層は、地域別得票と出口調査から推定した値です。
- この表で作った数値を、実際の世論調査結果として公表しないでください。

## 出典とライセンス

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（報告書・集計は CC BY 4.0）
- キャラクター画像：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 選挙の数値：ノーカットニュース・デジタルタイムズ・マネートゥデイ・韓国経済の報道（2025-06）、原典は中央選挙管理委員会

---

<a id="en"></a>

# Poll Reweighting Lab (Special Edition X1)

A repository on estimating the opinions of the whole electorate from polls where strongly partisan supporters respond more often.
By Ahn Sangsun (CEO, M-Robo Inc.) · AI-assisted production

| Files | Content |
|---|---|
| `index.html` | Front page (GitHub Pages) |
| `X1_poll_reweighting.html` | Explainer page v2 — five correction steps + background literature + synthetic-world setup and realism checks + program comparison results + publication checklist (single HTML) |
| `pollcal/` | Correction method comparison program (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Program output (7 scenarios × 100 runs × 7 methods). The explainer page embeds this file directly |
| `frame_v0.html` | Post-stratification frame v0 results page (provisional) |
| `data/frame_v0_with_pastvote.csv` | Age 6 × Sex 2 × Province 17 × 2025 presidential election last vote 5 = 1,020 cells |
| `data/frame_v0_age_sex_prov_edu.csv` | Age 6 × sex 2 × region 17 × education 4 = 816 cells |
| `data/frame_v0_checks.json` | Calibration error, national reproduction value, comparison with exit poll, per-region source marks, assumptions |
| `data/kep_exitpoll_2025_age_sex.csv` | Exit poll age and sex vote shares from the three broadcasters (as reported) |
| `scripts/build_frame.py` | Building the post-stratification frame |
| `scripts/region_2025.py` | Regional vote shares and turnout (with source marks; to be replaced with NEC source) |
| `scripts/make_poststrat_frame.py` | Build an exact frame from the synthetic Korean microdata (run on PC) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Rebuild `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Specification for producing the explainer page images |
| `docs/KG_00_registry_X1_additions.json` | Additions to the knowledge graph registry |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector at the top of the menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first open a Korean page, if your browser language is supported, you are moved to that language edition. If you open a translated address, it opens as-is.
- Append `?lang=en` or similar to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Correction method comparison program (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Settings live in one place, `pollcal/config.py`, and each value is marked with its basis (source / calibration / assumption).
- Methods compared: raw mean, post-stratification, raking (past vote), MRP (Laplace-approximate Bayes), XGBoost/LightGBM + post-stratification, and the three-step weighting from the original working paper (baseline).
- Evaluation: mean error and root-mean-square error against the true value, 95% interval coverage, effective sample size, computation time (recorded for the run environment), contribution breakdown, election-level cross-validation, and a published-table check example.

## Rebuild the post-stratification frame

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Caution

- `frame_v0` is a provisional version. The synthetic Korean joint distribution is approximated from six pairwise cross-tabulations, and some regional vote shares are filled from exit polls. The source of each value is marked in `frame_v0.html` and `data/frame_v0_checks.json`.
- The synthetic Korean data has no political-leaning variable. The past-vote layer is a value estimated from regional vote shares and exit polls.
- Do not publish figures built from this table as if they were actual poll results.

## Sources and licenses

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (report and tabulations CC BY 4.0)
- Character art: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Election figures: NocutNews, Digital Times, Money Today, Hankyung reports (2025-06); originals from the National Election Commission

---

<a id="zh"></a>

# 民调校正研究室（特别篇 X1）

这是一个仓库，讨论如何通过强烈支持者更多参与的民调，来推断整体选民的看法。
作者：安相善（M-Robo 公司 CEO）· AI 协助制作

| 文件 | 内容 |
|---|---|
| `index.html` | 首页（GitHub Pages） |
| `X1_poll_reweighting.html` | 解说页面 v2 — 校正方法五个步骤 + 背景文献 + 虚拟世界设定与合理性检验 + 方法比较结果 + 发布检查清单（单一 HTML） |
| `pollcal/` | 校正方法比较程序（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | 程序运行结果（7个情景 × 100次 × 方法7）。解说页面直接引用此文件 |
| `frame_v0.html` | 事后分层表 v0 结果页面（临时版） |
| `data/frame_v0_with_pastvote.csv` | 年龄6 × 性别2 × 地区17 × 2025总统选举上次投票5 = 1,020个格子 |
| `data/frame_v0_age_sex_prov_edu.csv` | 年龄6 × 性别2 × 地区17 × 学历4 = 816个格子 |
| `data/frame_v0_checks.json` | 误差、全国重现值、与出口民调对比、各地区来源标记、假设 |
| `data/kep_exitpoll_2025_age_sex.csv` | 方送三台出口民调的年龄、性别得票（报道数据） |
| `scripts/build_frame.py` | 制作事后分层表 |
| `scripts/region_2025.py` | 各地区得票与投票率（含来源标记，计划替换为选举委员会原始数据） |
| `scripts/make_poststrat_frame.py` | 用虚拟韩国人原始数据生成精确表（在电脑上运行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | 重新生成 `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | 解说页面配图制作说明书 |
| `docs/KG_00_registry_X1_additions.json` | 知识图谱登记册新增部分 |

## 语言

本系列可用韩文原版以及6种外语版本阅读。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言将保存在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，将自动跳转到对应语言版本。若通过译文地址访问，则直接打开该版本。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 立即查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 校正方法比较程序（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 所有设置集中在 `pollcal/config.py` 中，每个数值均标注依据（数据 / 校准 / 假设）。
- 比较方法：原始平均、事后分层、Raking（上次投票）、MRP（Laplace 近似贝叶斯）、XGBoost·LightGBM + 事后分层，以及原始 working paper 的三步加权公式（基准线）。
- 评估指标：与真值相比的平均误差与均方根误差、95%区间覆盖率、有效样本量、计算时间（记录运行环境）、贡献分解、按选举单位的交叉验证，以及公开结果表的检查示例。

## 重新制作事后分层表

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` 为临时版本。虚拟韩国人的联合分布由6个两两汇总表近似，部分地区得票以出口民调补充。各数值的来源标注于 `frame_v0.html` 与 `data/frame_v0_checks.json` 中。
- 虚拟韩国人数据中没有政治倾向变量。上次投票群体是根据地区得票与出口民调估算的数值。
- 请勿将依据本表得出的数字当作真实民调结果公布。

## 来源与许可

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（报告与汇总 CC BY 4.0）
- 角色插画：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 选举数据：NoCut News、Digital Times、Money Today、Hankyung 报道（2025-06），原始来源为中央选举管理委员会

---

<a id="ja"></a>

# 世論調査補正研究室（特別編 X1）

熱心な支持層がより多く答える世論調査で、有権者全体の考えを推定する方法を扱うリポジトリです。
文・安相善（株式会社M-Robo 代表）· AI補助で制作

| ファイル | 内容 |
|---|---|
| `index.html` | トップページ（GitHub Pages） |
| `X1_poll_reweighting.html` | 解説ページ v2 — 補正法5段階 + 背景文献 + 仮想世界の設定・現実性チェック + プログラム比較結果 + 公表チェックリスト（単一 HTML） |
| `pollcal/` | 補正法比較プログラム（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | プログラムの実行結果（7シナリオ × 100回 × 方法7）。解説ページがこのファイルをそのまま読み込む |
| `frame_v0.html` | 事後層化表 v0 の結果ページ（暫定版） |
| `data/frame_v0_with_pastvote.csv` | 年齢6 × 性別2 × 地域17 × 2025年大統領選の前回投票5 = 1,020セル |
| `data/frame_v0_age_sex_prov_edu.csv` | 年齢6 × 性別2 × 地域17 × 学歴4 = 816セル |
| `data/frame_v0_checks.json` | 合わせ込みの誤差、全国の再現値、出口調査との比較、地域別の出典表示、仮定 |
| `data/kep_exitpoll_2025_age_sex.csv` | 放送3社の出口調査による年齢・性別の得票（報道基準） |
| `scripts/build_frame.py` | 事後層化表の作り方 |
| `scripts/region_2025.py` | 地域別の得票・投票率（出典表示付き、選管の原データへの置き換え予定） |
| `scripts/make_poststrat_frame.py` | 仮想韓国人の原データから正確な表を作る（PCで実行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` の作り直し |
| `docs/IMG_X1_poll_reweighting.md` | 解説ページの画像制作仕様書 |
| `docs/KG_00_registry_X1_additions.json` | 知識グラフの登録簿への追加分 |

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 補正法比較プログラム（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 設定は `pollcal/config.py` の一か所にあり、値ごとに根拠（資料 / 合わせ込み / 仮定）を示しています。
- 比較する方法：単純平均、事後層化、レイキング（前回投票）、MRP（ラプラス近似のベイズ）、XGBoost・LightGBM + 事後層化、元のワーキングペーパーの3段階加重式（基準線）。
- 評価：真の値に対する平均誤差・二乗平均平方根誤差、95%区間の被覆率、有効標本数、計算時間（実行環境を記録）、寄与の分解、選挙単位の交差検証、公開結果表のチェック例。

## 事後層化表の作り直し

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` は暫定版です。仮想韓国人の結合分布は変数ペアごとの集計表6個で近似し、地域別得票の一部は出口調査で補完しました。各値の出典は `frame_v0.html` と `data/frame_v0_checks.json` に示しています。
- 仮想韓国人データには政治志向の変数がありません。前回投票層は、地域別得票と出口調査から推定した値です。
- この表で作った数値を、実際の世論調査結果として公表しないでください。

## 出典とライセンス

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（報告書・集計は CC BY 4.0）
- キャラクター画像：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 選挙の数値：ノーカットニュース・デジタルタイムズ・マネートゥデイ・韓国経済の報道（2025-06）、原典は中央選挙管理委員会

---

<a id="uz"></a>

# So‘rov tuzatish laboratoriyasi (maxsus son X1)

Faol qo‘llab-quvvatlovchilar ko‘proq javob beradigan so‘rovdan butun saylovchilar fikrini taxmin qilish usulini o‘rganadigan ombor.
Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari) · AI yordamida tayyorlangan

| Fayllar | Mazmun |
|---|---|
| `index.html` | Bosh sahifa (GitHub Pages) |
| `X1_poll_reweighting.html` | Sharh sahifasi v2 — tuzatish usulining besh bosqichi + ilmiy adabiyot + sun‘iy dunyo sozlamalari va realligini tekshirish + dasturlar taqqoslash natijalari + e‘lon qilish nazorat ro‘yxati (bitta HTML) |
| `pollcal/` | Tuzatish usullarini taqqoslash dasturi (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Dastur natijasi (7 ssenariy × 100 marta × 7 usul). Sharh sahifasi shu faylni o‘zgartirmasdan ko‘rsatadi |
| `frame_v0.html` | Post-stratifikatsiya jadvali v0 natija sahifasi (vaqtinchalik variant) |
| `data/frame_v0_with_pastvote.csv` | Yosh 6 × jins 2 × shahar/viloyat 17 × 2025 prezident saylovi oldingi saylov 5 = 1 020 katak |
| `data/frame_v0_age_sex_prov_edu.csv` | Yosh 6 × jins 2 × viloyat 17 × ta‘lim 4 = 816 katakcha |
| `data/frame_v0_checks.json` | Xato chegarasi, milliy takror qiymat, chiqish so‘rovi bilan solishtirish, viloyat manbalarining belgilari, taxminlar |
| `data/kep_exitpoll_2025_age_sex.csv` | KBS, MBC, SBS chiqish so‘rovi yosh va jins bo‘yicha ovozlari (e‘lon qilingan ma‘lumot) |
| `scripts/build_frame.py` | Post-stratifikatsiya jadvalini tuzish |
| `scripts/region_2025.py` | Viloyat bo‘yicha ovozlar va faollik (manbalar belgilari bilan, Saylov komissiyasining asl ma‘lumotlari bilan almashtiriladi) |
| `scripts/make_poststrat_frame.py` | Sun‘iy koreys aholisi asl ma‘lumotlaridan aniq jadval tuzish (kompyuterda ishga tushiriladi) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` ni qayta tuzish |
| `docs/IMG_X1_poll_reweighting.md` | Sharh sahifasi rasmlarini ishlab chiqarish spetsifikatsiyasi |
| `docs/KG_00_registry_X1_additions.json` | Bilim grafigi reyestriga qo‘shimchalar |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi variantda o‘qilishi mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi variantga o‘tiladi. Tarjima manzili orqali kirsangiz, shu holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, shu tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzatish usullarini taqqoslash dasturi (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Sozlamalar `pollcal/config.py` faylining bir joyida turadi, har bir qiymat asosi bilan (ma‘lumot / moslash / taxmin) belgilangan.
- Taqqoslanadigan usullar: xom o‘rtacha, post-stratifikatsiya, raking (o‘tgan ovoz), MRP (Laplas yaqinlashuvi bilan Bayes), XGBoost·LightGBM + post-stratifikatsiya, asl working paper dagi uch bosqichli og‘irlash formulasi (asos chizig‘i).
- Baholash: haqiqiy qiymatdan o‘rtacha xato va o‘rtacha kvadrat xato, 95% oraliq qamrovi, samarali hajm, hisoblash vaqti (muhit yozib olinadi), hissa taqsimoti, saylov birligi bo‘yicha o‘zaro tekshiruv, ochiq natijalar jadvalini tekshirish misoli.

## Post-stratifikatsiya jadvalini qayta tuzish

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Ogohlantirish

- `frame_v0` vaqtinchalik variant. Sun‘iy koreys aholisi birikma taqsimoti 6 ta juftlik jadvali bilan taxminiy tiklangan, viloyat ovozlarining bir qismi chiqish so‘rovi bilan to‘ldirilgan. Har bir qiymatning manbasi `frame_v0.html` va `data/frame_v0_checks.json` da ko‘rsatilgan.
- Sun‘iy koreys aholisi ma‘lumotlarida siyosiy moyillik o‘zgaruvchisi yo‘q. O‘tgan ovoz qatlamlari viloyat bo‘yicha ovozlar va chiqish so‘rovi orqali taxmin qilingan qiymatlar.
- Bu jadval bilan olingan raqamlarni haqiqiy so‘rov natijasi sifatida e‘lon qilmang.

## Manbalar va litsenziya

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (hisobot va yig‘indilar CC BY 4.0)
- Personaj rasmlari: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Saylov raqamlari: Nocut News, Digital Times, Money Today, Hankyung xabarlari (2025-06), asl manba — Markaziy saylov komissiyasi

---

<a id="ru"></a>

# Лаборатория взвешивания опросов (спецвыпуск X1)

Репозиторий о том, как по опросу, где охотнее отвечают сторонники крайних взглядов, оценить мнение всех избирателей.
Автор: Ahn Sangsun (генеральный директор M-Robo) · создано с помощью ИИ

| Файлы | Содержание |
|---|---|
| `index.html` | Первая страница (GitHub Pages) |
| `X1_poll_reweighting.html` | Страница-пояснение v2 — пять шагов взвешивания + литература + настройка выдуманного мира и проверка правдоподобия + результаты сравнения программ + чек-лист публикации (один HTML) |
| `pollcal/` | Программа сравнения методов взвешивания (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Результаты программы (7 сценариев × 100 повторов × 7 методов). Страница-пояснение берёт этот файл как есть |
| `frame_v0.html` | Страница результатов таблицы постратификации v0 (черновик) |
| `data/frame_v0_with_pastvote.csv` | Возраст 6 × пол 2 × регион 17 × итоги прошлых выборов 2025 года 5 = 1 020 ячеек |
| `data/frame_v0_age_sex_prov_edu.csv` | Возраст 6 × пол 2 × регион 17 × образование 4 = 816 ячеек |
| `data/frame_v0_checks.json` | Ошибка подгонки, воспроизведение итогов по стране, сравнение с экзит-полом, отметки источников по регионам, допущения |
| `data/kep_exitpoll_2025_age_sex.csv` | Экзит-пол трёх телеканалов по возрасту и полу (по публикациям СМИ) |
| `scripts/build_frame.py` | Как построить таблицу постратификации |
| `scripts/region_2025.py` | Голоса и явка по регионам (с отметками источников, будут заменены данными ЦИК) |
| `scripts/make_poststrat_frame.py` | Точная таблица из исходных данных синтетических корейцев (запускается на ПК) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Пересоздание `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Спецификация изображений для страницы-пояснения |
| `docs/KG_00_registry_X1_additions.json` | Дополнения реестра графа знаний |

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы будете перенаправлены на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть нужный язык сразу, добавьте в конец адреса `?lang=en` (или другой код).
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Программа сравнения методов взвешивания (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Настройки находятся в одном месте, `pollcal/config.py`, и у каждого значения указано основание (данные / подгонка / допущение).
- Сравниваемые методы: сырое среднее, постратификация, рейкинг (по прошлому голосованию), MRP (байесовское с аппроксимацией Лапласа), XGBoost·LightGBM + постратификация и трёхшаговая формула из исходной рабочей статьи (базовая линия).
- Оценка: средняя ошибка и среднеквадратичная ошибка относительно истинного значения, доля попаданий в 95% интервал, эффективный размер выборки, время расчёта (с записью среды выполнения), разложение вклада, перекрёстная проверка по выборам, пример проверки опубликованных таблиц.

## Пересоздание таблицы постратификации

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Внимание

- `frame_v0` — черновик. Совместное распределение синтетических корейцев приближено по шести таблицам попарных связей, а часть голосов по регионам дополнена экзит-полом. Источник каждого значения указан в `frame_v0.html` и `data/frame_v0_checks.json`.
- В данных синтетических корейцев нет переменной политических предпочтений. Слой прошлого голосования — оценка по результатам по регионам и экзит-полу.
- Не публикуйте цифры, полученные по этой таблице, как настоящие результаты опроса.

## Источники и лицензии

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (отчёт и сводные таблицы CC BY 4.0)
- Изображения персонажей: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Данные выборов: публикации Nocut News, Digital Times, Money Today, Hankyung (июнь 2025), первоисточник — Центральная избирательная комиссия

---

<a id="vi"></a>

# Phòng thí nghiệm hiệu chỉnh khảo sát ý kiến (Số đặc biệt X1)

Kho lưu trữ về cách ước lượng quan điểm của toàn bộ cử tri từ khảo sát mà người ủng hộ mạnh trả lời nhiều hơn.
Ahn Sangsun (Giám đốc điều hành M-Robo) · Có sự hỗ trợ của AI

| Tệp | Nội dung |
|---|---|
| `index.html` | Trang chủ (GitHub Pages) |
| `X1_poll_reweighting.html` | Trang giải thích v2 — năm bước hiệu chỉnh + tài liệu nền + thiết lập thế giới giả lập và kiểm tra tính thực tế + kết quả so sánh chương trình + bảng kiểm trước khi công bố (một HTML) |
| `pollcal/` | Chương trình so sánh phương pháp hiệu chỉnh (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Kết quả chạy chương trình (7 kịch bản × 100 lần × 7 phương pháp). Trang giải thích nhúng nguyên file này |
| `frame_v0.html` | Trang kết quả bảng hậu phân tầng v0 (bản tạm thời) |
| `data/frame_v0_with_pastvote.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × bầu cử tổng thống 2025 5 = 1.020 ô |
| `data/frame_v0_age_sex_prov_edu.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × học vấn 4 = 816 ô |
| `data/frame_v0_checks.json` | Sai số đo lường, tái tạo toàn quốc, so với khảo sát đầu ra, ký hiệu nguồn theo tỉnh/thành, các giả định |
| `data/kep_exitpoll_2025_age_sex.csv` | Số phiếu theo tuổi·giới của khảo sát đầu ra KBS·MBC·SBS (theo báo chí) |
| `scripts/build_frame.py` | Làm bảng hậu phân tầng |
| `scripts/region_2025.py` | Số phiếu và tỷ lệ đi bầu theo tỉnh/thành (có ký hiệu nguồn, dự kiến thay bằng số liệu gốc của Ủy ban Bầu cử) |
| `scripts/make_poststrat_frame.py` | Tạo bảng chính xác từ dữ liệu gốc cử tri giả lập (chạy trên máy tính cá nhân) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Dựng lại `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Bản đặc tả hình ảnh trang giải thích |
| `docs/KG_00_registry_X1_additions.json` | Phần bổ sung vào sổ đăng ký đồ thị tri thức |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong ô 🌐 ngôn ngữ ở menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` (ví dụ) vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Chương trình so sánh phương pháp hiệu chỉnh (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Cấu hình nằm trong một file `pollcal/config.py`, mỗi giá trị đều ghi rõ căn cứ (dữ liệu / tự chỉnh / giả định).
- Các phương pháp so sánh: trung bình thô, hậu phân tầng, raking (bầu cử trước), MRP (xấp xỉ Laplace Bayes), XGBoost·LightGBM + hậu phân tầng, và công thức trọng số ba bước của working paper gốc (mốc so sánh).
- Đánh giá: sai số trung bình và căn bậc hai sai số bình phương so với giá trị thật, tỷ lệ khoảng tin cậy 95% chứa giá trị thật, cỡ mẫu hiệu dụng, thời gian tính (ghi lại môi trường chạy), phân rã đóng góp, kiểm định chéo theo cuộc bầu cử, ví dụ kiểm tra bảng kết quả công khai.

## Làm lại bảng hậu phân tầng

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Lưu ý

- `frame_v0` là bản tạm thời. Phân bố kết hợp cử tri giả lập được xấp xỉ bằng 6 bảng tổng hợp cặp biến, và một phần số phiếu theo tỉnh/thành được bổ sung từ khảo sát đầu ra. Nguồn của từng giá trị được ghi trong `frame_v0.html` và `data/frame_v0_checks.json`.
- Dữ liệu cử tri giả lập không có biến xu hướng chính trị. Lớp bầu cử trước là giá trị ước tính từ số phiếu theo tỉnh/thành và khảo sát đầu ra.
- Đừng công bố các con số tạo từ bảng này như kết quả khảo sát ý kiến thực.

## Nguồn và giấy phép

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (báo cáo·tổng hợp CC BY 4.0)
- Hình nhân vật: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Số liệu bầu cử: báo chí NoCut News, Digital Times, Money Today, Hankyung (2025-06); nguồn gốc là Ủy ban Bầu cử Trung ương

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# So‘rov tuzatish laboratoriyasi (maxsus son X1)

Faol qo‘llab-quvvatlovchilar ko‘proq javob beradigan so‘rovdan butun saylovchilar fikrini taxmin qilish usulini o‘rganadigan ombor.
Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari) · AI yordamida tayyorlangan

| Fayllar | Mazmun |
|---|---|
| `index.html` | Bosh sahifa (GitHub Pages) |
| `X1_poll_reweighting.html` | Sharh sahifasi v2 — tuzatish usulining besh bosqichi + ilmiy adabiyot + sun‘iy dunyo sozlamalari va realligini tekshirish + dasturlar taqqoslash natijalari + e‘lon qilish nazorat ro‘yxati (bitta HTML) |
| `pollcal/` | Tuzatish usullarini taqqoslash dasturi (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Dastur natijasi (7 ssenariy × 100 marta × 7 usul). Sharh sahifasi shu faylni o‘zgartirmasdan ko‘rsatadi |
| `frame_v0.html` | Post-stratifikatsiya jadvali v0 natija sahifasi (vaqtinchalik variant) |
| `data/frame_v0_with_pastvote.csv` | Yosh 6 × jins 2 × shahar/viloyat 17 × 2025 prezident saylovi oldingi saylov 5 = 1 020 katak |
| `data/frame_v0_age_sex_prov_edu.csv` | Yosh 6 × jins 2 × viloyat 17 × ta‘lim 4 = 816 katakcha |
| `data/frame_v0_checks.json` | Xato chegarasi, milliy takror qiymat, chiqish so‘rovi bilan solishtirish, viloyat manbalarining belgilari, taxminlar |
| `data/kep_exitpoll_2025_age_sex.csv` | KBS, MBC, SBS chiqish so‘rovi yosh va jins bo‘yicha ovozlari (e‘lon qilingan ma‘lumot) |
| `scripts/build_frame.py` | Post-stratifikatsiya jadvalini tuzish |
| `scripts/region_2025.py` | Viloyat bo‘yicha ovozlar va faollik (manbalar belgilari bilan, Saylov komissiyasining asl ma‘lumotlari bilan almashtiriladi) |
| `scripts/make_poststrat_frame.py` | Sun‘iy koreys aholisi asl ma‘lumotlaridan aniq jadval tuzish (kompyuterda ishga tushiriladi) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` ni qayta tuzish |
| `docs/IMG_X1_poll_reweighting.md` | Sharh sahifasi rasmlarini ishlab chiqarish spetsifikatsiyasi |
| `docs/KG_00_registry_X1_additions.json` | Bilim grafigi reyestriga qo‘shimchalar |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi variantda o‘qilishi mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi variantga o‘tiladi. Tarjima manzili orqali kirsangiz, shu holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, shu tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzatish usullarini taqqoslash dasturi (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Sozlamalar `pollcal/config.py` faylining bir joyida turadi, har bir qiymat asosi bilan (ma‘lumot / moslash / taxmin) belgilangan.
- Taqqoslanadigan usullar: xom o‘rtacha, post-stratifikatsiya, raking (o‘tgan ovoz), MRP (Laplas yaqinlashuvi bilan Bayes), XGBoost·LightGBM + post-stratifikatsiya, asl working paper dagi uch bosqichli og‘irlash formulasi (asos chizig‘i).
- Baholash: haqiqiy qiymatdan o‘rtacha xato va o‘rtacha kvadrat xato, 95% oraliq qamrovi, samarali hajm, hisoblash vaqti (muhit yozib olinadi), hissa taqsimoti, saylov birligi bo‘yicha o‘zaro tekshiruv, ochiq natijalar jadvalini tekshirish misoli.

## Post-stratifikatsiya jadvalini qayta tuzish

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Ogohlantirish

- `frame_v0` vaqtinchalik variant. Sun‘iy koreys aholisi birikma taqsimoti 6 ta juftlik jadvali bilan taxminiy tiklangan, viloyat ovozlarining bir qismi chiqish so‘rovi bilan to‘ldirilgan. Har bir qiymatning manbasi `frame_v0.html` va `data/frame_v0_checks.json` da ko‘rsatilgan.
- Sun‘iy koreys aholisi ma‘lumotlarida siyosiy moyillik o‘zgaruvchisi yo‘q. O‘tgan ovoz qatlamlari viloyat bo‘yicha ovozlar va chiqish so‘rovi orqali taxmin qilingan qiymatlar.
- Bu jadval bilan olingan raqamlarni haqiqiy so‘rov natijasi sifatida e‘lon qilmang.

## Manbalar va litsenziya

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (hisobot va yig‘indilar CC BY 4.0)
- Personaj rasmlari: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Saylov raqamlari: Nocut News, Digital Times, Money Today, Hankyung xabarlari (2025-06), asl manba — Markaziy saylov komissiyasi

---

<a id="en"></a>

# Poll Reweighting Lab (Special Edition X1)

A repository on estimating the opinions of the whole electorate from polls where strongly partisan supporters respond more often.
By Ahn Sangsun (CEO, M-Robo Inc.) · AI-assisted production

| Files | Content |
|---|---|
| `index.html` | Front page (GitHub Pages) |
| `X1_poll_reweighting.html` | Explainer page v2 — five correction steps + background literature + synthetic-world setup and realism checks + program comparison results + publication checklist (single HTML) |
| `pollcal/` | Correction method comparison program (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Program output (7 scenarios × 100 runs × 7 methods). The explainer page embeds this file directly |
| `frame_v0.html` | Post-stratification frame v0 results page (provisional) |
| `data/frame_v0_with_pastvote.csv` | Age 6 × Sex 2 × Province 17 × 2025 presidential election last vote 5 = 1,020 cells |
| `data/frame_v0_age_sex_prov_edu.csv` | Age 6 × sex 2 × region 17 × education 4 = 816 cells |
| `data/frame_v0_checks.json` | Calibration error, national reproduction value, comparison with exit poll, per-region source marks, assumptions |
| `data/kep_exitpoll_2025_age_sex.csv` | Exit poll age and sex vote shares from the three broadcasters (as reported) |
| `scripts/build_frame.py` | Building the post-stratification frame |
| `scripts/region_2025.py` | Regional vote shares and turnout (with source marks; to be replaced with NEC source) |
| `scripts/make_poststrat_frame.py` | Build an exact frame from the synthetic Korean microdata (run on PC) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Rebuild `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Specification for producing the explainer page images |
| `docs/KG_00_registry_X1_additions.json` | Additions to the knowledge graph registry |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector at the top of the menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first open a Korean page, if your browser language is supported, you are moved to that language edition. If you open a translated address, it opens as-is.
- Append `?lang=en` or similar to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Correction method comparison program (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Settings live in one place, `pollcal/config.py`, and each value is marked with its basis (source / calibration / assumption).
- Methods compared: raw mean, post-stratification, raking (past vote), MRP (Laplace-approximate Bayes), XGBoost/LightGBM + post-stratification, and the three-step weighting from the original working paper (baseline).
- Evaluation: mean error and root-mean-square error against the true value, 95% interval coverage, effective sample size, computation time (recorded for the run environment), contribution breakdown, election-level cross-validation, and a published-table check example.

## Rebuild the post-stratification frame

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Caution

- `frame_v0` is a provisional version. The synthetic Korean joint distribution is approximated from six pairwise cross-tabulations, and some regional vote shares are filled from exit polls. The source of each value is marked in `frame_v0.html` and `data/frame_v0_checks.json`.
- The synthetic Korean data has no political-leaning variable. The past-vote layer is a value estimated from regional vote shares and exit polls.
- Do not publish figures built from this table as if they were actual poll results.

## Sources and licenses

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (report and tabulations CC BY 4.0)
- Character art: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Election figures: NocutNews, Digital Times, Money Today, Hankyung reports (2025-06); originals from the National Election Commission

---

<a id="zh"></a>

# 民调校正研究室（特别篇 X1）

这是一个仓库，讨论如何通过强烈支持者更多参与的民调，来推断整体选民的看法。
作者：安相善（M-Robo 公司 CEO）· AI 协助制作

| 文件 | 内容 |
|---|---|
| `index.html` | 首页（GitHub Pages） |
| `X1_poll_reweighting.html` | 解说页面 v2 — 校正方法五个步骤 + 背景文献 + 虚拟世界设定与合理性检验 + 方法比较结果 + 发布检查清单（单一 HTML） |
| `pollcal/` | 校正方法比较程序（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | 程序运行结果（7个情景 × 100次 × 方法7）。解说页面直接引用此文件 |
| `frame_v0.html` | 事后分层表 v0 结果页面（临时版） |
| `data/frame_v0_with_pastvote.csv` | 年龄6 × 性别2 × 地区17 × 2025总统选举上次投票5 = 1,020个格子 |
| `data/frame_v0_age_sex_prov_edu.csv` | 年龄6 × 性别2 × 地区17 × 学历4 = 816个格子 |
| `data/frame_v0_checks.json` | 误差、全国重现值、与出口民调对比、各地区来源标记、假设 |
| `data/kep_exitpoll_2025_age_sex.csv` | 方送三台出口民调的年龄、性别得票（报道数据） |
| `scripts/build_frame.py` | 制作事后分层表 |
| `scripts/region_2025.py` | 各地区得票与投票率（含来源标记，计划替换为选举委员会原始数据） |
| `scripts/make_poststrat_frame.py` | 用虚拟韩国人原始数据生成精确表（在电脑上运行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | 重新生成 `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | 解说页面配图制作说明书 |
| `docs/KG_00_registry_X1_additions.json` | 知识图谱登记册新增部分 |

## 语言

本系列可用韩文原版以及6种外语版本阅读。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言将保存在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，将自动跳转到对应语言版本。若通过译文地址访问，则直接打开该版本。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 立即查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 校正方法比较程序（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 所有设置集中在 `pollcal/config.py` 中，每个数值均标注依据（数据 / 校准 / 假设）。
- 比较方法：原始平均、事后分层、Raking（上次投票）、MRP（Laplace 近似贝叶斯）、XGBoost·LightGBM + 事后分层，以及原始 working paper 的三步加权公式（基准线）。
- 评估指标：与真值相比的平均误差与均方根误差、95%区间覆盖率、有效样本量、计算时间（记录运行环境）、贡献分解、按选举单位的交叉验证，以及公开结果表的检查示例。

## 重新制作事后分层表

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` 为临时版本。虚拟韩国人的联合分布由6个两两汇总表近似，部分地区得票以出口民调补充。各数值的来源标注于 `frame_v0.html` 与 `data/frame_v0_checks.json` 中。
- 虚拟韩国人数据中没有政治倾向变量。上次投票群体是根据地区得票与出口民调估算的数值。
- 请勿将依据本表得出的数字当作真实民调结果公布。

## 来源与许可

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（报告与汇总 CC BY 4.0）
- 角色插画：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 选举数据：NoCut News、Digital Times、Money Today、Hankyung 报道（2025-06），原始来源为中央选举管理委员会

---

<a id="ja"></a>

# 世論調査補正研究室（特別編 X1）

熱心な支持層がより多く答える世論調査で、有権者全体の考えを推定する方法を扱うリポジトリです。
文・安相善（株式会社M-Robo 代表）· AI補助で制作

| ファイル | 内容 |
|---|---|
| `index.html` | トップページ（GitHub Pages） |
| `X1_poll_reweighting.html` | 解説ページ v2 — 補正法5段階 + 背景文献 + 仮想世界の設定・現実性チェック + プログラム比較結果 + 公表チェックリスト（単一 HTML） |
| `pollcal/` | 補正法比較プログラム（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | プログラムの実行結果（7シナリオ × 100回 × 方法7）。解説ページがこのファイルをそのまま読み込む |
| `frame_v0.html` | 事後層化表 v0 の結果ページ（暫定版） |
| `data/frame_v0_with_pastvote.csv` | 年齢6 × 性別2 × 地域17 × 2025年大統領選の前回投票5 = 1,020セル |
| `data/frame_v0_age_sex_prov_edu.csv` | 年齢6 × 性別2 × 地域17 × 学歴4 = 816セル |
| `data/frame_v0_checks.json` | 合わせ込みの誤差、全国の再現値、出口調査との比較、地域別の出典表示、仮定 |
| `data/kep_exitpoll_2025_age_sex.csv` | 放送3社の出口調査による年齢・性別の得票（報道基準） |
| `scripts/build_frame.py` | 事後層化表の作り方 |
| `scripts/region_2025.py` | 地域別の得票・投票率（出典表示付き、選管の原データへの置き換え予定） |
| `scripts/make_poststrat_frame.py` | 仮想韓国人の原データから正確な表を作る（PCで実行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` の作り直し |
| `docs/IMG_X1_poll_reweighting.md` | 解説ページの画像制作仕様書 |
| `docs/KG_00_registry_X1_additions.json` | 知識グラフの登録簿への追加分 |

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 補正法比較プログラム（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 設定は `pollcal/config.py` の一か所にあり、値ごとに根拠（資料 / 合わせ込み / 仮定）を示しています。
- 比較する方法：単純平均、事後層化、レイキング（前回投票）、MRP（ラプラス近似のベイズ）、XGBoost・LightGBM + 事後層化、元のワーキングペーパーの3段階加重式（基準線）。
- 評価：真の値に対する平均誤差・二乗平均平方根誤差、95%区間の被覆率、有効標本数、計算時間（実行環境を記録）、寄与の分解、選挙単位の交差検証、公開結果表のチェック例。

## 事後層化表の作り直し

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` は暫定版です。仮想韓国人の結合分布は変数ペアごとの集計表6個で近似し、地域別得票の一部は出口調査で補完しました。各値の出典は `frame_v0.html` と `data/frame_v0_checks.json` に示しています。
- 仮想韓国人データには政治志向の変数がありません。前回投票層は、地域別得票と出口調査から推定した値です。
- この表で作った数値を、実際の世論調査結果として公表しないでください。

## 出典とライセンス

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（報告書・集計は CC BY 4.0）
- キャラクター画像：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 選挙の数値：ノーカットニュース・デジタルタイムズ・マネートゥデイ・韓国経済の報道（2025-06）、原典は中央選挙管理委員会

---

<a id="uz"></a>

# So‘rov tuzatish laboratoriyasi (maxsus son X1)

Faol qo‘llab-quvvatlovchilar ko‘proq javob beradigan so‘rovdan butun saylovchilar fikrini taxmin qilish usulini o‘rganadigan ombor.
Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari) · AI yordamida tayyorlangan

| Fayllar | Mazmun |
|---|---|
| `index.html` | Bosh sahifa (GitHub Pages) |
| `X1_poll_reweighting.html` | Sharh sahifasi v2 — tuzatish usulining besh bosqichi + ilmiy adabiyot + sun‘iy dunyo sozlamalari va realligini tekshirish + dasturlar taqqoslash natijalari + e‘lon qilish nazorat ro‘yxati (bitta HTML) |
| `pollcal/` | Tuzatish usullarini taqqoslash dasturi (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Dastur natijasi (7 ssenariy × 100 marta × 7 usul). Sharh sahifasi shu faylni o‘zgartirmasdan ko‘rsatadi |
| `frame_v0.html` | Post-stratifikatsiya jadvali v0 natija sahifasi (vaqtinchalik variant) |
| `data/frame_v0_with_pastvote.csv` | Yosh 6 × jins 2 × shahar/viloyat 17 × 2025 prezident saylovi oldingi saylov 5 = 1 020 katak |
| `data/frame_v0_age_sex_prov_edu.csv` | Yosh 6 × jins 2 × viloyat 17 × ta‘lim 4 = 816 katakcha |
| `data/frame_v0_checks.json` | Xato chegarasi, milliy takror qiymat, chiqish so‘rovi bilan solishtirish, viloyat manbalarining belgilari, taxminlar |
| `data/kep_exitpoll_2025_age_sex.csv` | KBS, MBC, SBS chiqish so‘rovi yosh va jins bo‘yicha ovozlari (e‘lon qilingan ma‘lumot) |
| `scripts/build_frame.py` | Post-stratifikatsiya jadvalini tuzish |
| `scripts/region_2025.py` | Viloyat bo‘yicha ovozlar va faollik (manbalar belgilari bilan, Saylov komissiyasining asl ma‘lumotlari bilan almashtiriladi) |
| `scripts/make_poststrat_frame.py` | Sun‘iy koreys aholisi asl ma‘lumotlaridan aniq jadval tuzish (kompyuterda ishga tushiriladi) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` ni qayta tuzish |
| `docs/IMG_X1_poll_reweighting.md` | Sharh sahifasi rasmlarini ishlab chiqarish spetsifikatsiyasi |
| `docs/KG_00_registry_X1_additions.json` | Bilim grafigi reyestriga qo‘shimchalar |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi variantda o‘qilishi mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi variantga o‘tiladi. Tarjima manzili orqali kirsangiz, shu holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, shu tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzatish usullarini taqqoslash dasturi (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Sozlamalar `pollcal/config.py` faylining bir joyida turadi, har bir qiymat asosi bilan (ma‘lumot / moslash / taxmin) belgilangan.
- Taqqoslanadigan usullar: xom o‘rtacha, post-stratifikatsiya, raking (o‘tgan ovoz), MRP (Laplas yaqinlashuvi bilan Bayes), XGBoost·LightGBM + post-stratifikatsiya, asl working paper dagi uch bosqichli og‘irlash formulasi (asos chizig‘i).
- Baholash: haqiqiy qiymatdan o‘rtacha xato va o‘rtacha kvadrat xato, 95% oraliq qamrovi, samarali hajm, hisoblash vaqti (muhit yozib olinadi), hissa taqsimoti, saylov birligi bo‘yicha o‘zaro tekshiruv, ochiq natijalar jadvalini tekshirish misoli.

## Post-stratifikatsiya jadvalini qayta tuzish

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Ogohlantirish

- `frame_v0` vaqtinchalik variant. Sun‘iy koreys aholisi birikma taqsimoti 6 ta juftlik jadvali bilan taxminiy tiklangan, viloyat ovozlarining bir qismi chiqish so‘rovi bilan to‘ldirilgan. Har bir qiymatning manbasi `frame_v0.html` va `data/frame_v0_checks.json` da ko‘rsatilgan.
- Sun‘iy koreys aholisi ma‘lumotlarida siyosiy moyillik o‘zgaruvchisi yo‘q. O‘tgan ovoz qatlamlari viloyat bo‘yicha ovozlar va chiqish so‘rovi orqali taxmin qilingan qiymatlar.
- Bu jadval bilan olingan raqamlarni haqiqiy so‘rov natijasi sifatida e‘lon qilmang.

## Manbalar va litsenziya

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (hisobot va yig‘indilar CC BY 4.0)
- Personaj rasmlari: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Saylov raqamlari: Nocut News, Digital Times, Money Today, Hankyung xabarlari (2025-06), asl manba — Markaziy saylov komissiyasi

---

<a id="ru"></a>

# Лаборатория взвешивания опросов (спецвыпуск X1)

Репозиторий о том, как по опросу, где охотнее отвечают сторонники крайних взглядов, оценить мнение всех избирателей.
Автор: Ahn Sangsun (генеральный директор M-Robo) · создано с помощью ИИ

| Файлы | Содержание |
|---|---|
| `index.html` | Первая страница (GitHub Pages) |
| `X1_poll_reweighting.html` | Страница-пояснение v2 — пять шагов взвешивания + литература + настройка выдуманного мира и проверка правдоподобия + результаты сравнения программ + чек-лист публикации (один HTML) |
| `pollcal/` | Программа сравнения методов взвешивания (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Результаты программы (7 сценариев × 100 повторов × 7 методов). Страница-пояснение берёт этот файл как есть |
| `frame_v0.html` | Страница результатов таблицы постратификации v0 (черновик) |
| `data/frame_v0_with_pastvote.csv` | Возраст 6 × пол 2 × регион 17 × итоги прошлых выборов 2025 года 5 = 1 020 ячеек |
| `data/frame_v0_age_sex_prov_edu.csv` | Возраст 6 × пол 2 × регион 17 × образование 4 = 816 ячеек |
| `data/frame_v0_checks.json` | Ошибка подгонки, воспроизведение итогов по стране, сравнение с экзит-полом, отметки источников по регионам, допущения |
| `data/kep_exitpoll_2025_age_sex.csv` | Экзит-пол трёх телеканалов по возрасту и полу (по публикациям СМИ) |
| `scripts/build_frame.py` | Как построить таблицу постратификации |
| `scripts/region_2025.py` | Голоса и явка по регионам (с отметками источников, будут заменены данными ЦИК) |
| `scripts/make_poststrat_frame.py` | Точная таблица из исходных данных синтетических корейцев (запускается на ПК) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Пересоздание `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Спецификация изображений для страницы-пояснения |
| `docs/KG_00_registry_X1_additions.json` | Дополнения реестра графа знаний |

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы будете перенаправлены на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть нужный язык сразу, добавьте в конец адреса `?lang=en` (или другой код).
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Программа сравнения методов взвешивания (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Настройки находятся в одном месте, `pollcal/config.py`, и у каждого значения указано основание (данные / подгонка / допущение).
- Сравниваемые методы: сырое среднее, постратификация, рейкинг (по прошлому голосованию), MRP (байесовское с аппроксимацией Лапласа), XGBoost·LightGBM + постратификация и трёхшаговая формула из исходной рабочей статьи (базовая линия).
- Оценка: средняя ошибка и среднеквадратичная ошибка относительно истинного значения, доля попаданий в 95% интервал, эффективный размер выборки, время расчёта (с записью среды выполнения), разложение вклада, перекрёстная проверка по выборам, пример проверки опубликованных таблиц.

## Пересоздание таблицы постратификации

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Внимание

- `frame_v0` — черновик. Совместное распределение синтетических корейцев приближено по шести таблицам попарных связей, а часть голосов по регионам дополнена экзит-полом. Источник каждого значения указан в `frame_v0.html` и `data/frame_v0_checks.json`.
- В данных синтетических корейцев нет переменной политических предпочтений. Слой прошлого голосования — оценка по результатам по регионам и экзит-полу.
- Не публикуйте цифры, полученные по этой таблице, как настоящие результаты опроса.

## Источники и лицензии

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (отчёт и сводные таблицы CC BY 4.0)
- Изображения персонажей: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Данные выборов: публикации Nocut News, Digital Times, Money Today, Hankyung (июнь 2025), первоисточник — Центральная избирательная комиссия

---

<a id="vi"></a>

# Phòng thí nghiệm hiệu chỉnh khảo sát ý kiến (Số đặc biệt X1)

Kho lưu trữ về cách ước lượng quan điểm của toàn bộ cử tri từ khảo sát mà người ủng hộ mạnh trả lời nhiều hơn.
Ahn Sangsun (Giám đốc điều hành M-Robo) · Có sự hỗ trợ của AI

| Tệp | Nội dung |
|---|---|
| `index.html` | Trang chủ (GitHub Pages) |
| `X1_poll_reweighting.html` | Trang giải thích v2 — năm bước hiệu chỉnh + tài liệu nền + thiết lập thế giới giả lập và kiểm tra tính thực tế + kết quả so sánh chương trình + bảng kiểm trước khi công bố (một HTML) |
| `pollcal/` | Chương trình so sánh phương pháp hiệu chỉnh (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Kết quả chạy chương trình (7 kịch bản × 100 lần × 7 phương pháp). Trang giải thích nhúng nguyên file này |
| `frame_v0.html` | Trang kết quả bảng hậu phân tầng v0 (bản tạm thời) |
| `data/frame_v0_with_pastvote.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × bầu cử tổng thống 2025 5 = 1.020 ô |
| `data/frame_v0_age_sex_prov_edu.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × học vấn 4 = 816 ô |
| `data/frame_v0_checks.json` | Sai số đo lường, tái tạo toàn quốc, so với khảo sát đầu ra, ký hiệu nguồn theo tỉnh/thành, các giả định |
| `data/kep_exitpoll_2025_age_sex.csv` | Số phiếu theo tuổi·giới của khảo sát đầu ra KBS·MBC·SBS (theo báo chí) |
| `scripts/build_frame.py` | Làm bảng hậu phân tầng |
| `scripts/region_2025.py` | Số phiếu và tỷ lệ đi bầu theo tỉnh/thành (có ký hiệu nguồn, dự kiến thay bằng số liệu gốc của Ủy ban Bầu cử) |
| `scripts/make_poststrat_frame.py` | Tạo bảng chính xác từ dữ liệu gốc cử tri giả lập (chạy trên máy tính cá nhân) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Dựng lại `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Bản đặc tả hình ảnh trang giải thích |
| `docs/KG_00_registry_X1_additions.json` | Phần bổ sung vào sổ đăng ký đồ thị tri thức |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong ô 🌐 ngôn ngữ ở menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` (ví dụ) vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Chương trình so sánh phương pháp hiệu chỉnh (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Cấu hình nằm trong một file `pollcal/config.py`, mỗi giá trị đều ghi rõ căn cứ (dữ liệu / tự chỉnh / giả định).
- Các phương pháp so sánh: trung bình thô, hậu phân tầng, raking (bầu cử trước), MRP (xấp xỉ Laplace Bayes), XGBoost·LightGBM + hậu phân tầng, và công thức trọng số ba bước của working paper gốc (mốc so sánh).
- Đánh giá: sai số trung bình và căn bậc hai sai số bình phương so với giá trị thật, tỷ lệ khoảng tin cậy 95% chứa giá trị thật, cỡ mẫu hiệu dụng, thời gian tính (ghi lại môi trường chạy), phân rã đóng góp, kiểm định chéo theo cuộc bầu cử, ví dụ kiểm tra bảng kết quả công khai.

## Làm lại bảng hậu phân tầng

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Lưu ý

- `frame_v0` là bản tạm thời. Phân bố kết hợp cử tri giả lập được xấp xỉ bằng 6 bảng tổng hợp cặp biến, và một phần số phiếu theo tỉnh/thành được bổ sung từ khảo sát đầu ra. Nguồn của từng giá trị được ghi trong `frame_v0.html` và `data/frame_v0_checks.json`.
- Dữ liệu cử tri giả lập không có biến xu hướng chính trị. Lớp bầu cử trước là giá trị ước tính từ số phiếu theo tỉnh/thành và khảo sát đầu ra.
- Đừng công bố các con số tạo từ bảng này như kết quả khảo sát ý kiến thực.

## Nguồn và giấy phép

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (báo cáo·tổng hợp CC BY 4.0)
- Hình nhân vật: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Số liệu bầu cử: báo chí NoCut News, Digital Times, Money Today, Hankyung (2025-06); nguồn gốc là Ủy ban Bầu cử Trung ương

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Лаборатория взвешивания опросов (спецвыпуск X1)

Репозиторий о том, как по опросу, где охотнее отвечают сторонники крайних взглядов, оценить мнение всех избирателей.
Автор: Ahn Sangsun (генеральный директор M-Robo) · создано с помощью ИИ

| Файлы | Содержание |
|---|---|
| `index.html` | Первая страница (GitHub Pages) |
| `X1_poll_reweighting.html` | Страница-пояснение v2 — пять шагов взвешивания + литература + настройка выдуманного мира и проверка правдоподобия + результаты сравнения программ + чек-лист публикации (один HTML) |
| `pollcal/` | Программа сравнения методов взвешивания (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Результаты программы (7 сценариев × 100 повторов × 7 методов). Страница-пояснение берёт этот файл как есть |
| `frame_v0.html` | Страница результатов таблицы постратификации v0 (черновик) |
| `data/frame_v0_with_pastvote.csv` | Возраст 6 × пол 2 × регион 17 × итоги прошлых выборов 2025 года 5 = 1 020 ячеек |
| `data/frame_v0_age_sex_prov_edu.csv` | Возраст 6 × пол 2 × регион 17 × образование 4 = 816 ячеек |
| `data/frame_v0_checks.json` | Ошибка подгонки, воспроизведение итогов по стране, сравнение с экзит-полом, отметки источников по регионам, допущения |
| `data/kep_exitpoll_2025_age_sex.csv` | Экзит-пол трёх телеканалов по возрасту и полу (по публикациям СМИ) |
| `scripts/build_frame.py` | Как построить таблицу постратификации |
| `scripts/region_2025.py` | Голоса и явка по регионам (с отметками источников, будут заменены данными ЦИК) |
| `scripts/make_poststrat_frame.py` | Точная таблица из исходных данных синтетических корейцев (запускается на ПК) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Пересоздание `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Спецификация изображений для страницы-пояснения |
| `docs/KG_00_registry_X1_additions.json` | Дополнения реестра графа знаний |

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы будете перенаправлены на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть нужный язык сразу, добавьте в конец адреса `?lang=en` (или другой код).
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Программа сравнения методов взвешивания (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Настройки находятся в одном месте, `pollcal/config.py`, и у каждого значения указано основание (данные / подгонка / допущение).
- Сравниваемые методы: сырое среднее, постратификация, рейкинг (по прошлому голосованию), MRP (байесовское с аппроксимацией Лапласа), XGBoost·LightGBM + постратификация и трёхшаговая формула из исходной рабочей статьи (базовая линия).
- Оценка: средняя ошибка и среднеквадратичная ошибка относительно истинного значения, доля попаданий в 95% интервал, эффективный размер выборки, время расчёта (с записью среды выполнения), разложение вклада, перекрёстная проверка по выборам, пример проверки опубликованных таблиц.

## Пересоздание таблицы постратификации

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Внимание

- `frame_v0` — черновик. Совместное распределение синтетических корейцев приближено по шести таблицам попарных связей, а часть голосов по регионам дополнена экзит-полом. Источник каждого значения указан в `frame_v0.html` и `data/frame_v0_checks.json`.
- В данных синтетических корейцев нет переменной политических предпочтений. Слой прошлого голосования — оценка по результатам по регионам и экзит-полу.
- Не публикуйте цифры, полученные по этой таблице, как настоящие результаты опроса.

## Источники и лицензии

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (отчёт и сводные таблицы CC BY 4.0)
- Изображения персонажей: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Данные выборов: публикации Nocut News, Digital Times, Money Today, Hankyung (июнь 2025), первоисточник — Центральная избирательная комиссия

---

<a id="en"></a>

# Poll Reweighting Lab (Special Edition X1)

A repository on estimating the opinions of the whole electorate from polls where strongly partisan supporters respond more often.
By Ahn Sangsun (CEO, M-Robo Inc.) · AI-assisted production

| Files | Content |
|---|---|
| `index.html` | Front page (GitHub Pages) |
| `X1_poll_reweighting.html` | Explainer page v2 — five correction steps + background literature + synthetic-world setup and realism checks + program comparison results + publication checklist (single HTML) |
| `pollcal/` | Correction method comparison program (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Program output (7 scenarios × 100 runs × 7 methods). The explainer page embeds this file directly |
| `frame_v0.html` | Post-stratification frame v0 results page (provisional) |
| `data/frame_v0_with_pastvote.csv` | Age 6 × Sex 2 × Province 17 × 2025 presidential election last vote 5 = 1,020 cells |
| `data/frame_v0_age_sex_prov_edu.csv` | Age 6 × sex 2 × region 17 × education 4 = 816 cells |
| `data/frame_v0_checks.json` | Calibration error, national reproduction value, comparison with exit poll, per-region source marks, assumptions |
| `data/kep_exitpoll_2025_age_sex.csv` | Exit poll age and sex vote shares from the three broadcasters (as reported) |
| `scripts/build_frame.py` | Building the post-stratification frame |
| `scripts/region_2025.py` | Regional vote shares and turnout (with source marks; to be replaced with NEC source) |
| `scripts/make_poststrat_frame.py` | Build an exact frame from the synthetic Korean microdata (run on PC) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Rebuild `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Specification for producing the explainer page images |
| `docs/KG_00_registry_X1_additions.json` | Additions to the knowledge graph registry |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector at the top of the menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first open a Korean page, if your browser language is supported, you are moved to that language edition. If you open a translated address, it opens as-is.
- Append `?lang=en` or similar to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Correction method comparison program (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Settings live in one place, `pollcal/config.py`, and each value is marked with its basis (source / calibration / assumption).
- Methods compared: raw mean, post-stratification, raking (past vote), MRP (Laplace-approximate Bayes), XGBoost/LightGBM + post-stratification, and the three-step weighting from the original working paper (baseline).
- Evaluation: mean error and root-mean-square error against the true value, 95% interval coverage, effective sample size, computation time (recorded for the run environment), contribution breakdown, election-level cross-validation, and a published-table check example.

## Rebuild the post-stratification frame

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Caution

- `frame_v0` is a provisional version. The synthetic Korean joint distribution is approximated from six pairwise cross-tabulations, and some regional vote shares are filled from exit polls. The source of each value is marked in `frame_v0.html` and `data/frame_v0_checks.json`.
- The synthetic Korean data has no political-leaning variable. The past-vote layer is a value estimated from regional vote shares and exit polls.
- Do not publish figures built from this table as if they were actual poll results.

## Sources and licenses

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (report and tabulations CC BY 4.0)
- Character art: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Election figures: NocutNews, Digital Times, Money Today, Hankyung reports (2025-06); originals from the National Election Commission

---

<a id="zh"></a>

# 民调校正研究室（特别篇 X1）

这是一个仓库，讨论如何通过强烈支持者更多参与的民调，来推断整体选民的看法。
作者：安相善（M-Robo 公司 CEO）· AI 协助制作

| 文件 | 内容 |
|---|---|
| `index.html` | 首页（GitHub Pages） |
| `X1_poll_reweighting.html` | 解说页面 v2 — 校正方法五个步骤 + 背景文献 + 虚拟世界设定与合理性检验 + 方法比较结果 + 发布检查清单（单一 HTML） |
| `pollcal/` | 校正方法比较程序（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | 程序运行结果（7个情景 × 100次 × 方法7）。解说页面直接引用此文件 |
| `frame_v0.html` | 事后分层表 v0 结果页面（临时版） |
| `data/frame_v0_with_pastvote.csv` | 年龄6 × 性别2 × 地区17 × 2025总统选举上次投票5 = 1,020个格子 |
| `data/frame_v0_age_sex_prov_edu.csv` | 年龄6 × 性别2 × 地区17 × 学历4 = 816个格子 |
| `data/frame_v0_checks.json` | 误差、全国重现值、与出口民调对比、各地区来源标记、假设 |
| `data/kep_exitpoll_2025_age_sex.csv` | 方送三台出口民调的年龄、性别得票（报道数据） |
| `scripts/build_frame.py` | 制作事后分层表 |
| `scripts/region_2025.py` | 各地区得票与投票率（含来源标记，计划替换为选举委员会原始数据） |
| `scripts/make_poststrat_frame.py` | 用虚拟韩国人原始数据生成精确表（在电脑上运行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | 重新生成 `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | 解说页面配图制作说明书 |
| `docs/KG_00_registry_X1_additions.json` | 知识图谱登记册新增部分 |

## 语言

本系列可用韩文原版以及6种外语版本阅读。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言将保存在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，将自动跳转到对应语言版本。若通过译文地址访问，则直接打开该版本。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 立即查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 校正方法比较程序（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 所有设置集中在 `pollcal/config.py` 中，每个数值均标注依据（数据 / 校准 / 假设）。
- 比较方法：原始平均、事后分层、Raking（上次投票）、MRP（Laplace 近似贝叶斯）、XGBoost·LightGBM + 事后分层，以及原始 working paper 的三步加权公式（基准线）。
- 评估指标：与真值相比的平均误差与均方根误差、95%区间覆盖率、有效样本量、计算时间（记录运行环境）、贡献分解、按选举单位的交叉验证，以及公开结果表的检查示例。

## 重新制作事后分层表

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` 为临时版本。虚拟韩国人的联合分布由6个两两汇总表近似，部分地区得票以出口民调补充。各数值的来源标注于 `frame_v0.html` 与 `data/frame_v0_checks.json` 中。
- 虚拟韩国人数据中没有政治倾向变量。上次投票群体是根据地区得票与出口民调估算的数值。
- 请勿将依据本表得出的数字当作真实民调结果公布。

## 来源与许可

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（报告与汇总 CC BY 4.0）
- 角色插画：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 选举数据：NoCut News、Digital Times、Money Today、Hankyung 报道（2025-06），原始来源为中央选举管理委员会

---

<a id="ja"></a>

# 世論調査補正研究室（特別編 X1）

熱心な支持層がより多く答える世論調査で、有権者全体の考えを推定する方法を扱うリポジトリです。
文・安相善（株式会社M-Robo 代表）· AI補助で制作

| ファイル | 内容 |
|---|---|
| `index.html` | トップページ（GitHub Pages） |
| `X1_poll_reweighting.html` | 解説ページ v2 — 補正法5段階 + 背景文献 + 仮想世界の設定・現実性チェック + プログラム比較結果 + 公表チェックリスト（単一 HTML） |
| `pollcal/` | 補正法比較プログラム（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | プログラムの実行結果（7シナリオ × 100回 × 方法7）。解説ページがこのファイルをそのまま読み込む |
| `frame_v0.html` | 事後層化表 v0 の結果ページ（暫定版） |
| `data/frame_v0_with_pastvote.csv` | 年齢6 × 性別2 × 地域17 × 2025年大統領選の前回投票5 = 1,020セル |
| `data/frame_v0_age_sex_prov_edu.csv` | 年齢6 × 性別2 × 地域17 × 学歴4 = 816セル |
| `data/frame_v0_checks.json` | 合わせ込みの誤差、全国の再現値、出口調査との比較、地域別の出典表示、仮定 |
| `data/kep_exitpoll_2025_age_sex.csv` | 放送3社の出口調査による年齢・性別の得票（報道基準） |
| `scripts/build_frame.py` | 事後層化表の作り方 |
| `scripts/region_2025.py` | 地域別の得票・投票率（出典表示付き、選管の原データへの置き換え予定） |
| `scripts/make_poststrat_frame.py` | 仮想韓国人の原データから正確な表を作る（PCで実行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` の作り直し |
| `docs/IMG_X1_poll_reweighting.md` | 解説ページの画像制作仕様書 |
| `docs/KG_00_registry_X1_additions.json` | 知識グラフの登録簿への追加分 |

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 補正法比較プログラム（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 設定は `pollcal/config.py` の一か所にあり、値ごとに根拠（資料 / 合わせ込み / 仮定）を示しています。
- 比較する方法：単純平均、事後層化、レイキング（前回投票）、MRP（ラプラス近似のベイズ）、XGBoost・LightGBM + 事後層化、元のワーキングペーパーの3段階加重式（基準線）。
- 評価：真の値に対する平均誤差・二乗平均平方根誤差、95%区間の被覆率、有効標本数、計算時間（実行環境を記録）、寄与の分解、選挙単位の交差検証、公開結果表のチェック例。

## 事後層化表の作り直し

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` は暫定版です。仮想韓国人の結合分布は変数ペアごとの集計表6個で近似し、地域別得票の一部は出口調査で補完しました。各値の出典は `frame_v0.html` と `data/frame_v0_checks.json` に示しています。
- 仮想韓国人データには政治志向の変数がありません。前回投票層は、地域別得票と出口調査から推定した値です。
- この表で作った数値を、実際の世論調査結果として公表しないでください。

## 出典とライセンス

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（報告書・集計は CC BY 4.0）
- キャラクター画像：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 選挙の数値：ノーカットニュース・デジタルタイムズ・マネートゥデイ・韓国経済の報道（2025-06）、原典は中央選挙管理委員会

---

<a id="uz"></a>

# So‘rov tuzatish laboratoriyasi (maxsus son X1)

Faol qo‘llab-quvvatlovchilar ko‘proq javob beradigan so‘rovdan butun saylovchilar fikrini taxmin qilish usulini o‘rganadigan ombor.
Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari) · AI yordamida tayyorlangan

| Fayllar | Mazmun |
|---|---|
| `index.html` | Bosh sahifa (GitHub Pages) |
| `X1_poll_reweighting.html` | Sharh sahifasi v2 — tuzatish usulining besh bosqichi + ilmiy adabiyot + sun‘iy dunyo sozlamalari va realligini tekshirish + dasturlar taqqoslash natijalari + e‘lon qilish nazorat ro‘yxati (bitta HTML) |
| `pollcal/` | Tuzatish usullarini taqqoslash dasturi (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Dastur natijasi (7 ssenariy × 100 marta × 7 usul). Sharh sahifasi shu faylni o‘zgartirmasdan ko‘rsatadi |
| `frame_v0.html` | Post-stratifikatsiya jadvali v0 natija sahifasi (vaqtinchalik variant) |
| `data/frame_v0_with_pastvote.csv` | Yosh 6 × jins 2 × shahar/viloyat 17 × 2025 prezident saylovi oldingi saylov 5 = 1 020 katak |
| `data/frame_v0_age_sex_prov_edu.csv` | Yosh 6 × jins 2 × viloyat 17 × ta‘lim 4 = 816 katakcha |
| `data/frame_v0_checks.json` | Xato chegarasi, milliy takror qiymat, chiqish so‘rovi bilan solishtirish, viloyat manbalarining belgilari, taxminlar |
| `data/kep_exitpoll_2025_age_sex.csv` | KBS, MBC, SBS chiqish so‘rovi yosh va jins bo‘yicha ovozlari (e‘lon qilingan ma‘lumot) |
| `scripts/build_frame.py` | Post-stratifikatsiya jadvalini tuzish |
| `scripts/region_2025.py` | Viloyat bo‘yicha ovozlar va faollik (manbalar belgilari bilan, Saylov komissiyasining asl ma‘lumotlari bilan almashtiriladi) |
| `scripts/make_poststrat_frame.py` | Sun‘iy koreys aholisi asl ma‘lumotlaridan aniq jadval tuzish (kompyuterda ishga tushiriladi) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` ni qayta tuzish |
| `docs/IMG_X1_poll_reweighting.md` | Sharh sahifasi rasmlarini ishlab chiqarish spetsifikatsiyasi |
| `docs/KG_00_registry_X1_additions.json` | Bilim grafigi reyestriga qo‘shimchalar |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi variantda o‘qilishi mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi variantga o‘tiladi. Tarjima manzili orqali kirsangiz, shu holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, shu tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzatish usullarini taqqoslash dasturi (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Sozlamalar `pollcal/config.py` faylining bir joyida turadi, har bir qiymat asosi bilan (ma‘lumot / moslash / taxmin) belgilangan.
- Taqqoslanadigan usullar: xom o‘rtacha, post-stratifikatsiya, raking (o‘tgan ovoz), MRP (Laplas yaqinlashuvi bilan Bayes), XGBoost·LightGBM + post-stratifikatsiya, asl working paper dagi uch bosqichli og‘irlash formulasi (asos chizig‘i).
- Baholash: haqiqiy qiymatdan o‘rtacha xato va o‘rtacha kvadrat xato, 95% oraliq qamrovi, samarali hajm, hisoblash vaqti (muhit yozib olinadi), hissa taqsimoti, saylov birligi bo‘yicha o‘zaro tekshiruv, ochiq natijalar jadvalini tekshirish misoli.

## Post-stratifikatsiya jadvalini qayta tuzish

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Ogohlantirish

- `frame_v0` vaqtinchalik variant. Sun‘iy koreys aholisi birikma taqsimoti 6 ta juftlik jadvali bilan taxminiy tiklangan, viloyat ovozlarining bir qismi chiqish so‘rovi bilan to‘ldirilgan. Har bir qiymatning manbasi `frame_v0.html` va `data/frame_v0_checks.json` da ko‘rsatilgan.
- Sun‘iy koreys aholisi ma‘lumotlarida siyosiy moyillik o‘zgaruvchisi yo‘q. O‘tgan ovoz qatlamlari viloyat bo‘yicha ovozlar va chiqish so‘rovi orqali taxmin qilingan qiymatlar.
- Bu jadval bilan olingan raqamlarni haqiqiy so‘rov natijasi sifatida e‘lon qilmang.

## Manbalar va litsenziya

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (hisobot va yig‘indilar CC BY 4.0)
- Personaj rasmlari: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Saylov raqamlari: Nocut News, Digital Times, Money Today, Hankyung xabarlari (2025-06), asl manba — Markaziy saylov komissiyasi

---

<a id="ru"></a>

# Лаборатория взвешивания опросов (спецвыпуск X1)

Репозиторий о том, как по опросу, где охотнее отвечают сторонники крайних взглядов, оценить мнение всех избирателей.
Автор: Ahn Sangsun (генеральный директор M-Robo) · создано с помощью ИИ

| Файлы | Содержание |
|---|---|
| `index.html` | Первая страница (GitHub Pages) |
| `X1_poll_reweighting.html` | Страница-пояснение v2 — пять шагов взвешивания + литература + настройка выдуманного мира и проверка правдоподобия + результаты сравнения программ + чек-лист публикации (один HTML) |
| `pollcal/` | Программа сравнения методов взвешивания (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Результаты программы (7 сценариев × 100 повторов × 7 методов). Страница-пояснение берёт этот файл как есть |
| `frame_v0.html` | Страница результатов таблицы постратификации v0 (черновик) |
| `data/frame_v0_with_pastvote.csv` | Возраст 6 × пол 2 × регион 17 × итоги прошлых выборов 2025 года 5 = 1 020 ячеек |
| `data/frame_v0_age_sex_prov_edu.csv` | Возраст 6 × пол 2 × регион 17 × образование 4 = 816 ячеек |
| `data/frame_v0_checks.json` | Ошибка подгонки, воспроизведение итогов по стране, сравнение с экзит-полом, отметки источников по регионам, допущения |
| `data/kep_exitpoll_2025_age_sex.csv` | Экзит-пол трёх телеканалов по возрасту и полу (по публикациям СМИ) |
| `scripts/build_frame.py` | Как построить таблицу постратификации |
| `scripts/region_2025.py` | Голоса и явка по регионам (с отметками источников, будут заменены данными ЦИК) |
| `scripts/make_poststrat_frame.py` | Точная таблица из исходных данных синтетических корейцев (запускается на ПК) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Пересоздание `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Спецификация изображений для страницы-пояснения |
| `docs/KG_00_registry_X1_additions.json` | Дополнения реестра графа знаний |

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы будете перенаправлены на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть нужный язык сразу, добавьте в конец адреса `?lang=en` (или другой код).
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Программа сравнения методов взвешивания (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Настройки находятся в одном месте, `pollcal/config.py`, и у каждого значения указано основание (данные / подгонка / допущение).
- Сравниваемые методы: сырое среднее, постратификация, рейкинг (по прошлому голосованию), MRP (байесовское с аппроксимацией Лапласа), XGBoost·LightGBM + постратификация и трёхшаговая формула из исходной рабочей статьи (базовая линия).
- Оценка: средняя ошибка и среднеквадратичная ошибка относительно истинного значения, доля попаданий в 95% интервал, эффективный размер выборки, время расчёта (с записью среды выполнения), разложение вклада, перекрёстная проверка по выборам, пример проверки опубликованных таблиц.

## Пересоздание таблицы постратификации

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Внимание

- `frame_v0` — черновик. Совместное распределение синтетических корейцев приближено по шести таблицам попарных связей, а часть голосов по регионам дополнена экзит-полом. Источник каждого значения указан в `frame_v0.html` и `data/frame_v0_checks.json`.
- В данных синтетических корейцев нет переменной политических предпочтений. Слой прошлого голосования — оценка по результатам по регионам и экзит-полу.
- Не публикуйте цифры, полученные по этой таблице, как настоящие результаты опроса.

## Источники и лицензии

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (отчёт и сводные таблицы CC BY 4.0)
- Изображения персонажей: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Данные выборов: публикации Nocut News, Digital Times, Money Today, Hankyung (июнь 2025), первоисточник — Центральная избирательная комиссия

---

<a id="vi"></a>

# Phòng thí nghiệm hiệu chỉnh khảo sát ý kiến (Số đặc biệt X1)

Kho lưu trữ về cách ước lượng quan điểm của toàn bộ cử tri từ khảo sát mà người ủng hộ mạnh trả lời nhiều hơn.
Ahn Sangsun (Giám đốc điều hành M-Robo) · Có sự hỗ trợ của AI

| Tệp | Nội dung |
|---|---|
| `index.html` | Trang chủ (GitHub Pages) |
| `X1_poll_reweighting.html` | Trang giải thích v2 — năm bước hiệu chỉnh + tài liệu nền + thiết lập thế giới giả lập và kiểm tra tính thực tế + kết quả so sánh chương trình + bảng kiểm trước khi công bố (một HTML) |
| `pollcal/` | Chương trình so sánh phương pháp hiệu chỉnh (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Kết quả chạy chương trình (7 kịch bản × 100 lần × 7 phương pháp). Trang giải thích nhúng nguyên file này |
| `frame_v0.html` | Trang kết quả bảng hậu phân tầng v0 (bản tạm thời) |
| `data/frame_v0_with_pastvote.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × bầu cử tổng thống 2025 5 = 1.020 ô |
| `data/frame_v0_age_sex_prov_edu.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × học vấn 4 = 816 ô |
| `data/frame_v0_checks.json` | Sai số đo lường, tái tạo toàn quốc, so với khảo sát đầu ra, ký hiệu nguồn theo tỉnh/thành, các giả định |
| `data/kep_exitpoll_2025_age_sex.csv` | Số phiếu theo tuổi·giới của khảo sát đầu ra KBS·MBC·SBS (theo báo chí) |
| `scripts/build_frame.py` | Làm bảng hậu phân tầng |
| `scripts/region_2025.py` | Số phiếu và tỷ lệ đi bầu theo tỉnh/thành (có ký hiệu nguồn, dự kiến thay bằng số liệu gốc của Ủy ban Bầu cử) |
| `scripts/make_poststrat_frame.py` | Tạo bảng chính xác từ dữ liệu gốc cử tri giả lập (chạy trên máy tính cá nhân) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Dựng lại `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Bản đặc tả hình ảnh trang giải thích |
| `docs/KG_00_registry_X1_additions.json` | Phần bổ sung vào sổ đăng ký đồ thị tri thức |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong ô 🌐 ngôn ngữ ở menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` (ví dụ) vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Chương trình so sánh phương pháp hiệu chỉnh (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Cấu hình nằm trong một file `pollcal/config.py`, mỗi giá trị đều ghi rõ căn cứ (dữ liệu / tự chỉnh / giả định).
- Các phương pháp so sánh: trung bình thô, hậu phân tầng, raking (bầu cử trước), MRP (xấp xỉ Laplace Bayes), XGBoost·LightGBM + hậu phân tầng, và công thức trọng số ba bước của working paper gốc (mốc so sánh).
- Đánh giá: sai số trung bình và căn bậc hai sai số bình phương so với giá trị thật, tỷ lệ khoảng tin cậy 95% chứa giá trị thật, cỡ mẫu hiệu dụng, thời gian tính (ghi lại môi trường chạy), phân rã đóng góp, kiểm định chéo theo cuộc bầu cử, ví dụ kiểm tra bảng kết quả công khai.

## Làm lại bảng hậu phân tầng

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Lưu ý

- `frame_v0` là bản tạm thời. Phân bố kết hợp cử tri giả lập được xấp xỉ bằng 6 bảng tổng hợp cặp biến, và một phần số phiếu theo tỉnh/thành được bổ sung từ khảo sát đầu ra. Nguồn của từng giá trị được ghi trong `frame_v0.html` và `data/frame_v0_checks.json`.
- Dữ liệu cử tri giả lập không có biến xu hướng chính trị. Lớp bầu cử trước là giá trị ước tính từ số phiếu theo tỉnh/thành và khảo sát đầu ra.
- Đừng công bố các con số tạo từ bảng này như kết quả khảo sát ý kiến thực.

## Nguồn và giấy phép

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (báo cáo·tổng hợp CC BY 4.0)
- Hình nhân vật: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Số liệu bầu cử: báo chí NoCut News, Digital Times, Money Today, Hankyung (2025-06); nguồn gốc là Ủy ban Bầu cử Trung ương

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Phòng thí nghiệm hiệu chỉnh khảo sát ý kiến (Số đặc biệt X1)

Kho lưu trữ về cách ước lượng quan điểm của toàn bộ cử tri từ khảo sát mà người ủng hộ mạnh trả lời nhiều hơn.
Ahn Sangsun (Giám đốc điều hành M-Robo) · Có sự hỗ trợ của AI

| Tệp | Nội dung |
|---|---|
| `index.html` | Trang chủ (GitHub Pages) |
| `X1_poll_reweighting.html` | Trang giải thích v2 — năm bước hiệu chỉnh + tài liệu nền + thiết lập thế giới giả lập và kiểm tra tính thực tế + kết quả so sánh chương trình + bảng kiểm trước khi công bố (một HTML) |
| `pollcal/` | Chương trình so sánh phương pháp hiệu chỉnh (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Kết quả chạy chương trình (7 kịch bản × 100 lần × 7 phương pháp). Trang giải thích nhúng nguyên file này |
| `frame_v0.html` | Trang kết quả bảng hậu phân tầng v0 (bản tạm thời) |
| `data/frame_v0_with_pastvote.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × bầu cử tổng thống 2025 5 = 1.020 ô |
| `data/frame_v0_age_sex_prov_edu.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × học vấn 4 = 816 ô |
| `data/frame_v0_checks.json` | Sai số đo lường, tái tạo toàn quốc, so với khảo sát đầu ra, ký hiệu nguồn theo tỉnh/thành, các giả định |
| `data/kep_exitpoll_2025_age_sex.csv` | Số phiếu theo tuổi·giới của khảo sát đầu ra KBS·MBC·SBS (theo báo chí) |
| `scripts/build_frame.py` | Làm bảng hậu phân tầng |
| `scripts/region_2025.py` | Số phiếu và tỷ lệ đi bầu theo tỉnh/thành (có ký hiệu nguồn, dự kiến thay bằng số liệu gốc của Ủy ban Bầu cử) |
| `scripts/make_poststrat_frame.py` | Tạo bảng chính xác từ dữ liệu gốc cử tri giả lập (chạy trên máy tính cá nhân) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Dựng lại `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Bản đặc tả hình ảnh trang giải thích |
| `docs/KG_00_registry_X1_additions.json` | Phần bổ sung vào sổ đăng ký đồ thị tri thức |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong ô 🌐 ngôn ngữ ở menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` (ví dụ) vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Chương trình so sánh phương pháp hiệu chỉnh (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Cấu hình nằm trong một file `pollcal/config.py`, mỗi giá trị đều ghi rõ căn cứ (dữ liệu / tự chỉnh / giả định).
- Các phương pháp so sánh: trung bình thô, hậu phân tầng, raking (bầu cử trước), MRP (xấp xỉ Laplace Bayes), XGBoost·LightGBM + hậu phân tầng, và công thức trọng số ba bước của working paper gốc (mốc so sánh).
- Đánh giá: sai số trung bình và căn bậc hai sai số bình phương so với giá trị thật, tỷ lệ khoảng tin cậy 95% chứa giá trị thật, cỡ mẫu hiệu dụng, thời gian tính (ghi lại môi trường chạy), phân rã đóng góp, kiểm định chéo theo cuộc bầu cử, ví dụ kiểm tra bảng kết quả công khai.

## Làm lại bảng hậu phân tầng

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Lưu ý

- `frame_v0` là bản tạm thời. Phân bố kết hợp cử tri giả lập được xấp xỉ bằng 6 bảng tổng hợp cặp biến, và một phần số phiếu theo tỉnh/thành được bổ sung từ khảo sát đầu ra. Nguồn của từng giá trị được ghi trong `frame_v0.html` và `data/frame_v0_checks.json`.
- Dữ liệu cử tri giả lập không có biến xu hướng chính trị. Lớp bầu cử trước là giá trị ước tính từ số phiếu theo tỉnh/thành và khảo sát đầu ra.
- Đừng công bố các con số tạo từ bảng này như kết quả khảo sát ý kiến thực.

## Nguồn và giấy phép

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (báo cáo·tổng hợp CC BY 4.0)
- Hình nhân vật: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Số liệu bầu cử: báo chí NoCut News, Digital Times, Money Today, Hankyung (2025-06); nguồn gốc là Ủy ban Bầu cử Trung ương

---

<a id="en"></a>

# Poll Reweighting Lab (Special Edition X1)

A repository on estimating the opinions of the whole electorate from polls where strongly partisan supporters respond more often.
By Ahn Sangsun (CEO, M-Robo Inc.) · AI-assisted production

| Files | Content |
|---|---|
| `index.html` | Front page (GitHub Pages) |
| `X1_poll_reweighting.html` | Explainer page v2 — five correction steps + background literature + synthetic-world setup and realism checks + program comparison results + publication checklist (single HTML) |
| `pollcal/` | Correction method comparison program (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Program output (7 scenarios × 100 runs × 7 methods). The explainer page embeds this file directly |
| `frame_v0.html` | Post-stratification frame v0 results page (provisional) |
| `data/frame_v0_with_pastvote.csv` | Age 6 × Sex 2 × Province 17 × 2025 presidential election last vote 5 = 1,020 cells |
| `data/frame_v0_age_sex_prov_edu.csv` | Age 6 × sex 2 × region 17 × education 4 = 816 cells |
| `data/frame_v0_checks.json` | Calibration error, national reproduction value, comparison with exit poll, per-region source marks, assumptions |
| `data/kep_exitpoll_2025_age_sex.csv` | Exit poll age and sex vote shares from the three broadcasters (as reported) |
| `scripts/build_frame.py` | Building the post-stratification frame |
| `scripts/region_2025.py` | Regional vote shares and turnout (with source marks; to be replaced with NEC source) |
| `scripts/make_poststrat_frame.py` | Build an exact frame from the synthetic Korean microdata (run on PC) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Rebuild `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Specification for producing the explainer page images |
| `docs/KG_00_registry_X1_additions.json` | Additions to the knowledge graph registry |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector at the top of the menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Auto-switch: when you first open a Korean page, if your browser language is supported, you are moved to that language edition. If you open a translated address, it opens as-is.
- Append `?lang=en` or similar to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Correction method comparison program (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Settings live in one place, `pollcal/config.py`, and each value is marked with its basis (source / calibration / assumption).
- Methods compared: raw mean, post-stratification, raking (past vote), MRP (Laplace-approximate Bayes), XGBoost/LightGBM + post-stratification, and the three-step weighting from the original working paper (baseline).
- Evaluation: mean error and root-mean-square error against the true value, 95% interval coverage, effective sample size, computation time (recorded for the run environment), contribution breakdown, election-level cross-validation, and a published-table check example.

## Rebuild the post-stratification frame

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Caution

- `frame_v0` is a provisional version. The synthetic Korean joint distribution is approximated from six pairwise cross-tabulations, and some regional vote shares are filled from exit polls. The source of each value is marked in `frame_v0.html` and `data/frame_v0_checks.json`.
- The synthetic Korean data has no political-leaning variable. The past-vote layer is a value estimated from regional vote shares and exit polls.
- Do not publish figures built from this table as if they were actual poll results.

## Sources and licenses

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (report and tabulations CC BY 4.0)
- Character art: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Election figures: NocutNews, Digital Times, Money Today, Hankyung reports (2025-06); originals from the National Election Commission

---

<a id="zh"></a>

# 民调校正研究室（特别篇 X1）

这是一个仓库，讨论如何通过强烈支持者更多参与的民调，来推断整体选民的看法。
作者：安相善（M-Robo 公司 CEO）· AI 协助制作

| 文件 | 内容 |
|---|---|
| `index.html` | 首页（GitHub Pages） |
| `X1_poll_reweighting.html` | 解说页面 v2 — 校正方法五个步骤 + 背景文献 + 虚拟世界设定与合理性检验 + 方法比较结果 + 发布检查清单（单一 HTML） |
| `pollcal/` | 校正方法比较程序（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | 程序运行结果（7个情景 × 100次 × 方法7）。解说页面直接引用此文件 |
| `frame_v0.html` | 事后分层表 v0 结果页面（临时版） |
| `data/frame_v0_with_pastvote.csv` | 年龄6 × 性别2 × 地区17 × 2025总统选举上次投票5 = 1,020个格子 |
| `data/frame_v0_age_sex_prov_edu.csv` | 年龄6 × 性别2 × 地区17 × 学历4 = 816个格子 |
| `data/frame_v0_checks.json` | 误差、全国重现值、与出口民调对比、各地区来源标记、假设 |
| `data/kep_exitpoll_2025_age_sex.csv` | 方送三台出口民调的年龄、性别得票（报道数据） |
| `scripts/build_frame.py` | 制作事后分层表 |
| `scripts/region_2025.py` | 各地区得票与投票率（含来源标记，计划替换为选举委员会原始数据） |
| `scripts/make_poststrat_frame.py` | 用虚拟韩国人原始数据生成精确表（在电脑上运行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | 重新生成 `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | 解说页面配图制作说明书 |
| `docs/KG_00_registry_X1_additions.json` | 知识图谱登记册新增部分 |

## 语言

本系列可用韩文原版以及6种外语版本阅读。

- 选择方法：点击页面顶部菜单中的 🌐 语言选择框，或右下角的 🌐 横幅即可选择。所选语言将保存在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言为受支持语言，将自动跳转到对应语言版本。若通过译文地址访问，则直接打开该版本。
- 在地址末尾加上 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 立即查看 |
|---|---|---|
| 한국어 | `index.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [立即查看](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 校正方法比较程序（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 所有设置集中在 `pollcal/config.py` 中，每个数值均标注依据（数据 / 校准 / 假设）。
- 比较方法：原始平均、事后分层、Raking（上次投票）、MRP（Laplace 近似贝叶斯）、XGBoost·LightGBM + 事后分层，以及原始 working paper 的三步加权公式（基准线）。
- 评估指标：与真值相比的平均误差与均方根误差、95%区间覆盖率、有效样本量、计算时间（记录运行环境）、贡献分解、按选举单位的交叉验证，以及公开结果表的检查示例。

## 重新制作事后分层表

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` 为临时版本。虚拟韩国人的联合分布由6个两两汇总表近似，部分地区得票以出口民调补充。各数值的来源标注于 `frame_v0.html` 与 `data/frame_v0_checks.json` 中。
- 虚拟韩国人数据中没有政治倾向变量。上次投票群体是根据地区得票与出口民调估算的数值。
- 请勿将依据本表得出的数字当作真实民调结果公布。

## 来源与许可

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（报告与汇总 CC BY 4.0）
- 角色插画：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 选举数据：NoCut News、Digital Times、Money Today、Hankyung 报道（2025-06），原始来源为中央选举管理委员会

---

<a id="ja"></a>

# 世論調査補正研究室（特別編 X1）

熱心な支持層がより多く答える世論調査で、有権者全体の考えを推定する方法を扱うリポジトリです。
文・安相善（株式会社M-Robo 代表）· AI補助で制作

| ファイル | 内容 |
|---|---|
| `index.html` | トップページ（GitHub Pages） |
| `X1_poll_reweighting.html` | 解説ページ v2 — 補正法5段階 + 背景文献 + 仮想世界の設定・現実性チェック + プログラム比較結果 + 公表チェックリスト（単一 HTML） |
| `pollcal/` | 補正法比較プログラム（Python）。`python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | プログラムの実行結果（7シナリオ × 100回 × 方法7）。解説ページがこのファイルをそのまま読み込む |
| `frame_v0.html` | 事後層化表 v0 の結果ページ（暫定版） |
| `data/frame_v0_with_pastvote.csv` | 年齢6 × 性別2 × 地域17 × 2025年大統領選の前回投票5 = 1,020セル |
| `data/frame_v0_age_sex_prov_edu.csv` | 年齢6 × 性別2 × 地域17 × 学歴4 = 816セル |
| `data/frame_v0_checks.json` | 合わせ込みの誤差、全国の再現値、出口調査との比較、地域別の出典表示、仮定 |
| `data/kep_exitpoll_2025_age_sex.csv` | 放送3社の出口調査による年齢・性別の得票（報道基準） |
| `scripts/build_frame.py` | 事後層化表の作り方 |
| `scripts/region_2025.py` | 地域別の得票・投票率（出典表示付き、選管の原データへの置き換え予定） |
| `scripts/make_poststrat_frame.py` | 仮想韓国人の原データから正確な表を作る（PCで実行） |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` の作り直し |
| `docs/IMG_X1_poll_reweighting.md` | 解説ページの画像制作仕様書 |
| `docs/KG_00_registry_X1_additions.json` | 知識グラフの登録簿への追加分 |

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方：画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語ページに初めて入ったとき、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形式です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | 直接見る |
|---|---|---|
| 한국어 | `index.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接見る](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 補正法比較プログラム（pollcal）

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- 設定は `pollcal/config.py` の一か所にあり、値ごとに根拠（資料 / 合わせ込み / 仮定）を示しています。
- 比較する方法：単純平均、事後層化、レイキング（前回投票）、MRP（ラプラス近似のベイズ）、XGBoost・LightGBM + 事後層化、元のワーキングペーパーの3段階加重式（基準線）。
- 評価：真の値に対する平均誤差・二乗平均平方根誤差、95%区間の被覆率、有効標本数、計算時間（実行環境を記録）、寄与の分解、選挙単位の交差検証、公開結果表のチェック例。

## 事後層化表の作り直し

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## 注意

- `frame_v0` は暫定版です。仮想韓国人の結合分布は変数ペアごとの集計表6個で近似し、地域別得票の一部は出口調査で補完しました。各値の出典は `frame_v0.html` と `data/frame_v0_checks.json` に示しています。
- 仮想韓国人データには政治志向の変数がありません。前回投票層は、地域別得票と出口調査から推定した値です。
- この表で作った数値を、実際の世論調査結果として公表しないでください。

## 出典とライセンス

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit（報告書・集計は CC BY 4.0）
- キャラクター画像：adminmrobo/fruitfly-lab-expressions (ea5da3f)
- 選挙の数値：ノーカットニュース・デジタルタイムズ・マネートゥデイ・韓国経済の報道（2025-06）、原典は中央選挙管理委員会

---

<a id="uz"></a>

# So‘rov tuzatish laboratoriyasi (maxsus son X1)

Faol qo‘llab-quvvatlovchilar ko‘proq javob beradigan so‘rovdan butun saylovchilar fikrini taxmin qilish usulini o‘rganadigan ombor.
Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari) · AI yordamida tayyorlangan

| Fayllar | Mazmun |
|---|---|
| `index.html` | Bosh sahifa (GitHub Pages) |
| `X1_poll_reweighting.html` | Sharh sahifasi v2 — tuzatish usulining besh bosqichi + ilmiy adabiyot + sun‘iy dunyo sozlamalari va realligini tekshirish + dasturlar taqqoslash natijalari + e‘lon qilish nazorat ro‘yxati (bitta HTML) |
| `pollcal/` | Tuzatish usullarini taqqoslash dasturi (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Dastur natijasi (7 ssenariy × 100 marta × 7 usul). Sharh sahifasi shu faylni o‘zgartirmasdan ko‘rsatadi |
| `frame_v0.html` | Post-stratifikatsiya jadvali v0 natija sahifasi (vaqtinchalik variant) |
| `data/frame_v0_with_pastvote.csv` | Yosh 6 × jins 2 × shahar/viloyat 17 × 2025 prezident saylovi oldingi saylov 5 = 1 020 katak |
| `data/frame_v0_age_sex_prov_edu.csv` | Yosh 6 × jins 2 × viloyat 17 × ta‘lim 4 = 816 katakcha |
| `data/frame_v0_checks.json` | Xato chegarasi, milliy takror qiymat, chiqish so‘rovi bilan solishtirish, viloyat manbalarining belgilari, taxminlar |
| `data/kep_exitpoll_2025_age_sex.csv` | KBS, MBC, SBS chiqish so‘rovi yosh va jins bo‘yicha ovozlari (e‘lon qilingan ma‘lumot) |
| `scripts/build_frame.py` | Post-stratifikatsiya jadvalini tuzish |
| `scripts/region_2025.py` | Viloyat bo‘yicha ovozlar va faollik (manbalar belgilari bilan, Saylov komissiyasining asl ma‘lumotlari bilan almashtiriladi) |
| `scripts/make_poststrat_frame.py` | Sun‘iy koreys aholisi asl ma‘lumotlaridan aniq jadval tuzish (kompyuterda ishga tushiriladi) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | `frame_v0.html` ni qayta tuzish |
| `docs/IMG_X1_poll_reweighting.md` | Sharh sahifasi rasmlarini ishlab chiqarish spetsifikatsiyasi |
| `docs/KG_00_registry_X1_additions.json` | Bilim grafigi reyestriga qo‘shimchalar |

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi variantda o‘qilishi mumkin.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi marta kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi variantga o‘tiladi. Tarjima manzili orqali kirsangiz, shu holda ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, shu tilda darhol ochiladi.
- Tildagi fayl nomi `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Tuzatish usullarini taqqoslash dasturi (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Sozlamalar `pollcal/config.py` faylining bir joyida turadi, har bir qiymat asosi bilan (ma‘lumot / moslash / taxmin) belgilangan.
- Taqqoslanadigan usullar: xom o‘rtacha, post-stratifikatsiya, raking (o‘tgan ovoz), MRP (Laplas yaqinlashuvi bilan Bayes), XGBoost·LightGBM + post-stratifikatsiya, asl working paper dagi uch bosqichli og‘irlash formulasi (asos chizig‘i).
- Baholash: haqiqiy qiymatdan o‘rtacha xato va o‘rtacha kvadrat xato, 95% oraliq qamrovi, samarali hajm, hisoblash vaqti (muhit yozib olinadi), hissa taqsimoti, saylov birligi bo‘yicha o‘zaro tekshiruv, ochiq natijalar jadvalini tekshirish misoli.

## Post-stratifikatsiya jadvalini qayta tuzish

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Ogohlantirish

- `frame_v0` vaqtinchalik variant. Sun‘iy koreys aholisi birikma taqsimoti 6 ta juftlik jadvali bilan taxminiy tiklangan, viloyat ovozlarining bir qismi chiqish so‘rovi bilan to‘ldirilgan. Har bir qiymatning manbasi `frame_v0.html` va `data/frame_v0_checks.json` da ko‘rsatilgan.
- Sun‘iy koreys aholisi ma‘lumotlarida siyosiy moyillik o‘zgaruvchisi yo‘q. O‘tgan ovoz qatlamlari viloyat bo‘yicha ovozlar va chiqish so‘rovi orqali taxmin qilingan qiymatlar.
- Bu jadval bilan olingan raqamlarni haqiqiy so‘rov natijasi sifatida e‘lon qilmang.

## Manbalar va litsenziya

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (hisobot va yig‘indilar CC BY 4.0)
- Personaj rasmlari: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Saylov raqamlari: Nocut News, Digital Times, Money Today, Hankyung xabarlari (2025-06), asl manba — Markaziy saylov komissiyasi

---

<a id="ru"></a>

# Лаборатория взвешивания опросов (спецвыпуск X1)

Репозиторий о том, как по опросу, где охотнее отвечают сторонники крайних взглядов, оценить мнение всех избирателей.
Автор: Ahn Sangsun (генеральный директор M-Robo) · создано с помощью ИИ

| Файлы | Содержание |
|---|---|
| `index.html` | Первая страница (GitHub Pages) |
| `X1_poll_reweighting.html` | Страница-пояснение v2 — пять шагов взвешивания + литература + настройка выдуманного мира и проверка правдоподобия + результаты сравнения программ + чек-лист публикации (один HTML) |
| `pollcal/` | Программа сравнения методов взвешивания (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Результаты программы (7 сценариев × 100 повторов × 7 методов). Страница-пояснение берёт этот файл как есть |
| `frame_v0.html` | Страница результатов таблицы постратификации v0 (черновик) |
| `data/frame_v0_with_pastvote.csv` | Возраст 6 × пол 2 × регион 17 × итоги прошлых выборов 2025 года 5 = 1 020 ячеек |
| `data/frame_v0_age_sex_prov_edu.csv` | Возраст 6 × пол 2 × регион 17 × образование 4 = 816 ячеек |
| `data/frame_v0_checks.json` | Ошибка подгонки, воспроизведение итогов по стране, сравнение с экзит-полом, отметки источников по регионам, допущения |
| `data/kep_exitpoll_2025_age_sex.csv` | Экзит-пол трёх телеканалов по возрасту и полу (по публикациям СМИ) |
| `scripts/build_frame.py` | Как построить таблицу постратификации |
| `scripts/region_2025.py` | Голоса и явка по регионам (с отметками источников, будут заменены данными ЦИК) |
| `scripts/make_poststrat_frame.py` | Точная таблица из исходных данных синтетических корейцев (запускается на ПК) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Пересоздание `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Спецификация изображений для страницы-пояснения |
| `docs/KG_00_registry_X1_additions.json` | Дополнения реестра графа знаний |

## Язык

Этот цикл доступен на корейском оригинале и на шести переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом открытии корейской страницы, если язык браузера поддерживается, вы будете перенаправлены на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы открыть нужный язык сразу, добавьте в конец адреса `?lang=en` (или другой код).
- Файлы переводов имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Программа сравнения методов взвешивания (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Настройки находятся в одном месте, `pollcal/config.py`, и у каждого значения указано основание (данные / подгонка / допущение).
- Сравниваемые методы: сырое среднее, постратификация, рейкинг (по прошлому голосованию), MRP (байесовское с аппроксимацией Лапласа), XGBoost·LightGBM + постратификация и трёхшаговая формула из исходной рабочей статьи (базовая линия).
- Оценка: средняя ошибка и среднеквадратичная ошибка относительно истинного значения, доля попаданий в 95% интервал, эффективный размер выборки, время расчёта (с записью среды выполнения), разложение вклада, перекрёстная проверка по выборам, пример проверки опубликованных таблиц.

## Пересоздание таблицы постратификации

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Внимание

- `frame_v0` — черновик. Совместное распределение синтетических корейцев приближено по шести таблицам попарных связей, а часть голосов по регионам дополнена экзит-полом. Источник каждого значения указан в `frame_v0.html` и `data/frame_v0_checks.json`.
- В данных синтетических корейцев нет переменной политических предпочтений. Слой прошлого голосования — оценка по результатам по регионам и экзит-полу.
- Не публикуйте цифры, полученные по этой таблице, как настоящие результаты опроса.

## Источники и лицензии

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (отчёт и сводные таблицы CC BY 4.0)
- Изображения персонажей: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Данные выборов: публикации Nocut News, Digital Times, Money Today, Hankyung (июнь 2025), первоисточник — Центральная избирательная комиссия

---

<a id="vi"></a>

# Phòng thí nghiệm hiệu chỉnh khảo sát ý kiến (Số đặc biệt X1)

Kho lưu trữ về cách ước lượng quan điểm của toàn bộ cử tri từ khảo sát mà người ủng hộ mạnh trả lời nhiều hơn.
Ahn Sangsun (Giám đốc điều hành M-Robo) · Có sự hỗ trợ của AI

| Tệp | Nội dung |
|---|---|
| `index.html` | Trang chủ (GitHub Pages) |
| `X1_poll_reweighting.html` | Trang giải thích v2 — năm bước hiệu chỉnh + tài liệu nền + thiết lập thế giới giả lập và kiểm tra tính thực tế + kết quả so sánh chương trình + bảng kiểm trước khi công bố (một HTML) |
| `pollcal/` | Chương trình so sánh phương pháp hiệu chỉnh (Python). `python -m pollcal run` |
| `results/results.json`, `results/benchmark.csv` | Kết quả chạy chương trình (7 kịch bản × 100 lần × 7 phương pháp). Trang giải thích nhúng nguyên file này |
| `frame_v0.html` | Trang kết quả bảng hậu phân tầng v0 (bản tạm thời) |
| `data/frame_v0_with_pastvote.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × bầu cử tổng thống 2025 5 = 1.020 ô |
| `data/frame_v0_age_sex_prov_edu.csv` | Tuổi 6 × giới 2 × tỉnh/thành 17 × học vấn 4 = 816 ô |
| `data/frame_v0_checks.json` | Sai số đo lường, tái tạo toàn quốc, so với khảo sát đầu ra, ký hiệu nguồn theo tỉnh/thành, các giả định |
| `data/kep_exitpoll_2025_age_sex.csv` | Số phiếu theo tuổi·giới của khảo sát đầu ra KBS·MBC·SBS (theo báo chí) |
| `scripts/build_frame.py` | Làm bảng hậu phân tầng |
| `scripts/region_2025.py` | Số phiếu và tỷ lệ đi bầu theo tỉnh/thành (có ký hiệu nguồn, dự kiến thay bằng số liệu gốc của Ủy ban Bầu cử) |
| `scripts/make_poststrat_frame.py` | Tạo bảng chính xác từ dữ liệu gốc cử tri giả lập (chạy trên máy tính cá nhân) |
| `scripts/make_frame_page.py`, `scripts/frame_page_template.html` | Dựng lại `frame_v0.html` |
| `docs/IMG_X1_poll_reweighting.md` | Bản đặc tả hình ảnh trang giải thích |
| `docs/KG_00_registry_X1_additions.json` | Phần bổ sung vào sổ đăng ký đồ thị tri thức |

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong ô 🌐 ngôn ngữ ở menu đầu trang hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` (ví dụ) vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên file bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên file | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/my_article_08_poll_reweighting_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Chương trình so sánh phương pháp hiệu chỉnh (pollcal)

```bash
pip install -r requirements.txt
python -m pollcal run --out results          # 전체 비교, 약 2분
python -m pollcal quick --out results_quick  # 반복 10회 점검
```

- Cấu hình nằm trong một file `pollcal/config.py`, mỗi giá trị đều ghi rõ căn cứ (dữ liệu / tự chỉnh / giả định).
- Các phương pháp so sánh: trung bình thô, hậu phân tầng, raking (bầu cử trước), MRP (xấp xỉ Laplace Bayes), XGBoost·LightGBM + hậu phân tầng, và công thức trọng số ba bước của working paper gốc (mốc so sánh).
- Đánh giá: sai số trung bình và căn bậc hai sai số bình phương so với giá trị thật, tỷ lệ khoảng tin cậy 95% chứa giá trị thật, cỡ mẫu hiệu dụng, thời gian tính (ghi lại môi trường chạy), phân rã đóng góp, kiểm định chéo theo cuộc bầu cử, ví dụ kiểm tra bảng kết quả công khai.

## Làm lại bảng hậu phân tầng

```bash
git clone https://github.com/eopchang/nemotron-personas-korea-audit   # 변수 쌍별 집계표 사용
pip install numpy
python scripts/build_frame.py ../nemotron-personas-korea-audit
python scripts/make_frame_page.py
```

## Lưu ý

- `frame_v0` là bản tạm thời. Phân bố kết hợp cử tri giả lập được xấp xỉ bằng 6 bảng tổng hợp cặp biến, và một phần số phiếu theo tỉnh/thành được bổ sung từ khảo sát đầu ra. Nguồn của từng giá trị được ghi trong `frame_v0.html` và `data/frame_v0_checks.json`.
- Dữ liệu cử tri giả lập không có biến xu hướng chính trị. Lớp bầu cử trước là giá trị ước tính từ số phiếu theo tỉnh/thành và khảo sát đầu ra.
- Đừng công bố các con số tạo từ bảng này như kết quả khảo sát ý kiến thực.

## Nguồn và giấy phép

- NVIDIA, Nemotron-Personas-Korea (CC BY 4.0)
- Kim, Chang-Eop (2026), nemotron-personas-korea-audit (báo cáo·tổng hợp CC BY 4.0)
- Hình nhân vật: adminmrobo/fruitfly-lab-expressions (ea5da3f)
- Số liệu bầu cử: báo chí NoCut News, Digital Times, Money Today, Hankyung (2025-06); nguồn gốc là Ủy ban Bầu cử Trung ương

#!/usr/bin/env python3
"""
WA01 / 03 Executed Analysis Script (analyze_wa01_round3.py)
Performs:
  1. CSV3 Leave-One-Market-Out (LOMO) exact one-sided 95% Poisson upper-bound tests
     across the 6 newly disclosed markets (2026-12-16 release, data through 2026-09),
     benchmark underreporting ratio verification, and downward-scaling sensitivity.
  2. Task A CSV2 event-level granularity audit (83 rows, 11 columns), non-deduplication
     and zero-null validation, Road Type / In-Transport filtering verification,
     11-category Crash Type breakdown, independent extraction of the 5 injury and
     3 airbag records, 100% reconciliation against CSV3, and Harris (May 2026) /
     Orange (FL) scope audits.
"""
import io
import pandas as pd
import numpy as np
from scipy.stats import chi2, poisson

CSV3_RAW = """Outcome,Benchmark Comparison,County Name,Grouping Type,Conflict Partner Type Group,Waymo Count,Predicted Benchmark Count
Any Airbag Deployment,Any Airbag Deployment,Bexar,All Crashes,All Crashes,0,3.5468547416797334
Any Airbag Deployment,Any Airbag Deployment,Dallas,All Crashes,All Crashes,2,8.616221933757938
Any Airbag Deployment,Any Airbag Deployment,Davidson,All Crashes,All Crashes,0,7.193257031558769
Any Airbag Deployment,Any Airbag Deployment,Harris,All Crashes,All Crashes,0,4.9384223416734265
Any Airbag Deployment,Any Airbag Deployment,Miami-Dade,All Crashes,All Crashes,1,8.671527658245948
Any Airbag Deployment,Any Airbag Deployment,Orange,All Crashes,All Crashes,0,4.4158379139842685
Any Injury,Any-injury-reported,Bexar,All Crashes,All Crashes,0,4.896100425395609
Any Injury,Any-injury-reported,Dallas,All Crashes,All Crashes,2,11.591595344027093
Any Injury,Any-injury-reported,Davidson,All Crashes,All Crashes,1,14.106138067789903
Any Injury,Any-injury-reported,Harris,All Crashes,All Crashes,0,7.568706095648038
Any Injury,Any-injury-reported,Miami-Dade,All Crashes,All Crashes,1,17.131322227750736
Any Injury,Any-injury-reported,Orange,All Crashes,All Crashes,1,9.381162902032377
Any Injury,"Any-injury-reported (Observed, Dynamic)",Bexar,All Crashes,All Crashes,0,3.344061173573001
Any Injury,"Any-injury-reported (Observed, Dynamic)",Dallas,All Crashes,All Crashes,2,7.917996043555662
Any Injury,"Any-injury-reported (Observed, Dynamic)",Davidson,All Crashes,All Crashes,1,9.653027795289182
Any Injury,"Any-injury-reported (Observed, Dynamic)",Harris,All Crashes,All Crashes,0,5.170535775424841
Any Injury,"Any-injury-reported (Observed, Dynamic)",Miami-Dade,All Crashes,All Crashes,1,11.696219663058018
Any Injury,"Any-injury-reported (Observed, Dynamic)",Orange,All Crashes,All Crashes,1,6.404164552435446"""

CSV2_RAW = """SGO Report ID,SGO Report Version,SGO Amendment,Year Month,State,County,Road Type,Crash Type,Is NHTSA Reportable In-Transport,Is Any-Injury-Reported,Is Any Vehicle Airbag Deployment
30270-17175,1,Amendment 3,202609,Florida,Miami-Dade,Surface Street,Single Vehicle,True,False,False
30270-17137,1,Amendment 3,202609,Florida,Orange,Surface Street,V2V F2R,True,False,False
30270-17047,1,Amendment 3,202609,Florida,Miami-Dade,Surface Street,Secondary Crash,True,False,False
30270-16933,1,Amendment 3,202609,Florida,Miami-Dade,Surface Street,V2V Lateral,True,False,False
30270-16921,1,Amendment 3,202609,Florida,Miami-Dade,Surface Street,V2V Backing,True,False,False
30270-16898,1,Amendment 3,202609,Tennessee,Davidson,Surface Street,All Others,True,False,False
30270-16863,1,Amendment 3,202609,Florida,Miami-Dade,Surface Street,V2V Intersection,True,False,False
30270-16836,1,Amendment 3,202609,Tennessee,Davidson,Surface Street,V2V Head-on,True,False,False
30270-16826,1,Amendment 3,202609,Texas,Dallas,Surface Street,V2V Intersection,True,False,False
30270-16817,1,Amendment 3,202609,Tennessee,Davidson,Surface Street,V2V F2R,True,True,False
30270-16803,1,Amendment 3,202609,Florida,Miami-Dade,Surface Street,Secondary Crash,True,False,False
30270-16730,1,Amendment 3,202609,Tennessee,Davidson,Surface Street,Single Vehicle,True,False,False
30270-16716,1,Amendment 3,202609,Florida,Miami-Dade,Surface Street,V2V Backing,True,False,False
30270-16658,1,Amendment 3,202609,Florida,Miami-Dade,Surface Street,V2V Intersection,True,False,False
30270-16655,1,Amendment 3,202609,Texas,Harris,Surface Street,Single Vehicle,True,False,False
30270-16654,1,Amendment 3,202609,Texas,Harris,Surface Street,Single Vehicle,True,False,False
30270-16652,1,Amendment 3,202609,Florida,Miami-Dade,Surface Street,Single Vehicle,True,False,False
30270-16548,1,Amendment 3,202609,Florida,Miami-Dade,Freeway,Motorcycle,True,False,False
30270-16490,1,Amendment 3,202608,Florida,Miami-Dade,Surface Street,V2V F2R,True,False,False
30270-16461,1,Amendment 3,202608,Florida,Miami-Dade,Surface Street,Single Vehicle,True,False,False
30270-16364,1,Amendment 3,202608,Florida,Miami-Dade,Surface Street,V2V Head-on,True,False,False
30270-16361,1,Amendment 3,202608,Florida,Miami-Dade,Surface Street,V2V Intersection,True,False,False
30270-16356,1,Amendment 3,202608,Texas,Harris,Surface Street,V2V Intersection,True,False,False
30270-16352,1,Amendment 3,202608,Florida,Miami-Dade,Surface Street,V2V Backing,True,False,False
30270-16342,1,Amendment 3,202608,Texas,Harris,Surface Street,Single Vehicle,True,False,False
30270-16325,1,Amendment 3,202608,Texas,Dallas,Surface Street,Secondary Crash,True,True,True
30270-16287,1,Amendment 3,202608,Texas,Harris,Surface Street,Single Vehicle,True,False,False
30270-16276,1,Amendment 3,202608,Florida,Miami-Dade,Surface Street,V2V Head-on,True,False,False
30270-16262,1,Amendment 3,202608,Tennessee,Davidson,Surface Street,Single Vehicle,True,False,False
30270-16260,1,Amendment 3,202608,Texas,Dallas,Surface Street,V2V Lateral,True,False,False
30270-16196,1,Amendment 3,202608,Texas,Dallas,Surface Street,Secondary Crash,True,True,False
30270-16167,1,Amendment 3,202607,Texas,Dallas,Surface Street,V2V Lateral,True,False,False
30270-16165,1,Amendment 3,202607,Texas,Dallas,Surface Street,Secondary Crash,True,False,False
30270-16091,1,Amendment 3,202607,Texas,Dallas,Surface Street,V2V Backing,True,False,False
30270-16025,1,Amendment 3,202607,Texas,Dallas,Surface Street,V2V Backing,True,False,False
30270-15991,1,Amendment 3,202607,Tennessee,Davidson,Surface Street,V2V Lateral,True,False,False
30270-15988,1,Amendment 3,202607,Texas,Harris,Surface Street,V2V Head-on,True,False,False
30270-15987,1,Amendment 3,202607,Florida,Miami-Dade,Surface Street,V2V Head-on,False,False,False
30270-15939,1,Amendment 3,202607,Tennessee,Davidson,Surface Street,V2V F2R,True,False,False
30270-15934,1,Amendment 3,202607,Florida,Orange,Surface Street,Single Vehicle,True,False,False
30270-15933,1,Amendment 3,202607,Tennessee,Davidson,Surface Street,V2V F2R,True,False,False
30270-15830,1,Amendment 3,202607,Florida,Miami-Dade,Surface Street,Secondary Crash,True,True,False
30270-15662,1,Amendment 3,202606,Florida,Miami-Dade,Surface Street,V2V F2R,True,False,False
30270-15653,1,Amendment 3,202606,Florida,Miami-Dade,Surface Street,V2V Backing,True,False,False
30270-15640,1,Amendment 3,202606,Florida,Miami-Dade,Surface Street,Single Vehicle,True,False,False
30270-15631,1,Amendment 3,202606,Florida,Miami-Dade,Surface Street,All Others,False,False,False
30270-15553,1,Amendment 3,202606,Texas,Harris,Surface Street,Single Vehicle,True,False,False
30270-15494,1,Amendment 3,202606,Florida,Miami-Dade,Surface Street,V2V Intersection,True,False,True
30270-15468,1,Amendment 3,202606,Florida,Orange,Surface Street,Secondary Crash,True,True,False
30270-15392,1,Amendment 3,202606,Tennessee,Davidson,Surface Street,V2V Lateral,False,False,False
30270-15358,1,Amendment 3,202606,Florida,Miami-Dade,Surface Street,V2V Lateral,True,False,False
30270-15292,1,Amendment 3,202605,Florida,Miami-Dade,Surface Street,V2V Backing,True,False,False
30270-15263,1,Amendment 3,202605,Florida,Miami-Dade,Surface Street,V2V F2R,True,False,False
30270-15260,1,Amendment 3,202605,Florida,Miami-Dade,Surface Street,V2V Lateral,True,False,False
30270-15256,1,Amendment 3,202605,Tennessee,Davidson,Surface Street,V2V Backing,True,False,False
30270-15248,1,Amendment 3,202605,Texas,Harris,Surface Street,All Others,True,False,False
30270-15013,1,Amendment 3,202605,Texas,Harris,Surface Street,V2V Intersection,True,False,False
30270-14978,1,Amendment 3,202605,Florida,Miami-Dade,Surface Street,V2V Intersection,True,False,False
30270-14942,1,Amendment 3,202605,Texas,Dallas,Surface Street,Single Vehicle,True,False,False
30270-14895,1,Amendment 3,202605,Texas,Dallas,Surface Street,V2V F2R,True,False,False
30270-14940,1,Amendment 3,202604,Texas,Harris,Surface Street,V2V Backing,True,False,False
30270-14934,1,Amendment 3,202604,Texas,Bexar,Surface Street,V2V Backing,True,False,False
30270-14891,1,Amendment 3,202604,Tennessee,Davidson,Surface Street,V2V Backing,True,False,False
30270-14833,1,Amendment 3,202604,Florida,Miami-Dade,Surface Street,V2V F2R,True,False,False
30270-14827,1,Amendment 3,202604,Florida,Miami-Dade,Surface Street,V2V Lateral,True,False,False
30270-14717,1,Amendment 3,202604,Florida,Orange,Surface Street,V2V F2R,True,False,False
30270-14713,1,Amendment 3,202604,Texas,Bexar,Surface Street,V2V F2R,True,False,False
30270-14617,1,Amendment 3,202604,Florida,Orange,Surface Street,V2V F2R,True,False,False
30270-14585,1,Amendment 3,202604,Texas,Harris,Surface Street,V2V Lateral,True,False,False
30270-14479,1,Amendment 3,202603,Texas,Dallas,Surface Street,Single Vehicle,True,False,False
30270-14454,1,Amendment 3,202603,Texas,Harris,Surface Street,V2V Lateral,True,False,False
30270-14441,1,Amendment 3,202603,Florida,Orange,Surface Street,Single Vehicle,True,False,False
30270-14423,1,Amendment 3,202603,Texas,Dallas,Surface Street,V2V Intersection,True,False,False
30270-14346,1,Amendment 3,202603,Texas,Bexar,Surface Street,V2V Lateral,True,False,False
30270-14335,1,Amendment 3,202603,Florida,Miami-Dade,Surface Street,All Others,True,False,False
30270-14333,1,Amendment 3,202603,Texas,Dallas,Surface Street,V2V Head-on,True,False,False
30270-14274,1,Amendment 3,202603,Texas,Dallas,Surface Street,V2V F2R,True,False,True
30270-14196,1,Amendment 3,202603,Texas,Bexar,Surface Street,V2V Intersection,True,False,False
30270-14201,1,Amendment 3,202602,Florida,Orange,Surface Street,V2V F2R,True,False,False
30270-14151,1,Amendment 3,202602,Tennessee,Davidson,Surface Street,V2V Intersection,True,False,False
30270-14119,1,Amendment 3,202602,Texas,Harris,Surface Street,V2V Intersection,True,False,False
30270-13976,1,Amendment 3,202602,Florida,Orange,Surface Street,V2V F2R,True,False,False
30270-13881,1,Amendment 3,202601,Texas,Harris,Surface Street,V2V F2R,True,False,False"""

COUNTY_MARKET_INFO = {
    "Bexar": {"state": "Texas", "hub_market_label": "San Antonio", "csv1_ro_miles_m": 1.237},
    "Dallas": {"state": "Texas", "hub_market_label": "Dallas", "csv1_ro_miles_m": 3.551},
    "Davidson": {"state": "Tennessee", "hub_market_label": "Nashville", "csv1_ro_miles_m": 2.396},
    "Harris": {"state": "Texas", "hub_market_label": "Houston", "csv1_ro_miles_m": 1.957},
    "Miami-Dade": {"state": "Florida", "hub_market_label": "Miami", "csv1_ro_miles_m": 4.017},
    "Orange": {"state": "Florida", "hub_market_label": "Orlando", "csv1_ro_miles_m": 3.325},
}

OFFICIAL_CRASH_TYPES = [
    "Cyclist", "Motorcycle", "Pedestrian", "Single Vehicle",
    "V2V Backing", "V2V F2R", "V2V Head-on", "V2V Intersection",
    "V2V Lateral", "Secondary Crash", "All Others",
]


def exact_poisson_upper(k: int, conf_level: float = 0.95) -> float:
    """Exact one-sided upper confidence bound for Poisson mean: P(Poisson(mu) <= k) = 1 - conf_level."""
    if k < 0 or int(k) != k:
        raise ValueError(f"Invalid Poisson count k={k}")
    alpha = 1.0 - conf_level
    mu_u = 0.5 * chi2.ppf(conf_level, 2 * (k + 1))
    assert np.isclose(poisson.cdf(k, mu_u), alpha, atol=1e-12)
    return float(mu_u)


def main() -> None:
    df3 = pd.read_csv(io.StringIO(CSV3_RAW))
    df2 = pd.read_csv(io.StringIO(CSV2_RAW), dtype=str, keep_default_na=True)

    # Validate boolean columns strictly without coercing missing values to False
    for bcol in [
        "Is NHTSA Reportable In-Transport",
        "Is Any-Injury-Reported",
        "Is Any Vehicle Airbag Deployment",
    ]:
        invalid_vals = set(df2[bcol].dropna().unique()) - {"True", "False"}
        null_cnt = int(df2[bcol].isna().sum())
        assert null_cnt == 0 and not invalid_vals, f"Invalid {bcol}: nulls={null_cnt}, vals={invalid_vals}"

    print("=== 0. BENCHMARK UNDERREPORTING ADJUSTMENT RATIO CHECK ===")
    piv = df3.pivot(index="County Name", columns="Benchmark Comparison", values="Predicted Benchmark Count")
    piv["obs_to_adjusted_ratio"] = (
        piv["Any-injury-reported (Observed, Dynamic)"] / piv["Any-injury-reported"]
    )
    print(piv[["Any-injury-reported", "Any-injury-reported (Observed, Dynamic)", "obs_to_adjusted_ratio"]].to_string())

    print("\n=== 1. CSV3 LEAVE-ONE-MARKET-OUT (LOMO) EXACT POISSON TEST ===")
    lomo_results = {}
    for bcomp in [
        "Any-injury-reported (Observed, Dynamic)",
        "Any-injury-reported",
        "Any Airbag Deployment",
    ]:
        sub = df3[df3["Benchmark Comparison"] == bcomp].copy().sort_values("County Name")
        assert len(sub) == 6
        assert (sub["Grouping Type"] == "All Crashes").all()
        assert (sub["Conflict Partner Type Group"] == "All Crashes").all()
        tot_k = int(sub["Waymo Count"].sum())
        tot_e = float(sub["Predicted Benchmark Count"].sum())
        recs = []
        for _, r in sub.iterrows():
            c = r["County Name"]
            k5 = int(tot_k - int(r["Waymo Count"]))
            e5 = float(tot_e - float(r["Predicted Benchmark Count"]))
            mu95 = exact_poisson_upper(k5, 0.95)
            mu975 = exact_poisson_upper(k5, 0.975)
            mu_bonf = exact_poisson_upper(k5, 1.0 - 0.05 / 6.0)
            recs.append({
                "Omitted_County": c,
                "Hub_Market_Label": COUNTY_MARKET_INFO[c]["hub_market_label"],
                "Pooled5_k": k5,
                "Pooled5_E": e5,
                "Point_Ratio": k5 / e5,
                "Poisson_Mean_UB95": mu95,
                "Cond_UB95_Ratio": mu95 / e5,
                "Cond_UB975_Ratio": mu975 / e5,
                "Bonf6_UB95_Ratio": mu_bonf / e5,
            })
        res_df = pd.DataFrame(recs)
        lomo_results[bcomp] = (tot_k, tot_e, res_df)
        print(f"\nBenchmark Comparison: {bcomp}")
        print(
            f"All 6 Combined: k={tot_k}, E={tot_e:.12f}, "
            f"Point={tot_k/tot_e:.8f}, Cond_UB95={exact_poisson_upper(tot_k, 0.95)/tot_e:.8f}"
        )
        print(res_df.to_string(index=False))

    _, _, prim_df = lomo_results["Any-injury-reported (Observed, Dynamic)"]
    _, _, airbag_df = lomo_results["Any Airbag Deployment"]
    max_pt_row = prim_df.loc[prim_df["Point_Ratio"].idxmax()]
    max_ub_row = prim_df.loc[prim_df["Cond_UB95_Ratio"].idxmax()]

    print("\n=== 2. PRE-SPECIFIED DECISION & BENCHMARK SENSITIVITY ===")
    print(f"Descriptive claim falsified (any point ratio >= 0.5)? {bool((prim_df['Point_Ratio'] >= 0.5).any())}")
    print(f"Advancement criterion met (all 6 conditional 95% UBs < 0.5)? {bool((prim_df['Cond_UB95_Ratio'] < 0.5).all())}")
    print(f"Any airbag point ratio or upper limit at least 0.5? {bool((airbag_df['Point_Ratio'] >= 0.5).any() or (airbag_df['Cond_UB95_Ratio'] >= 0.5).any())}")
    print(
        f"Worst-case Point Ratio: omit {max_pt_row['Omitted_County']} ({max_pt_row['Hub_Market_Label']}): "
        f"k={max_pt_row['Pooled5_k']}, E={max_pt_row['Pooled5_E']:.12f}, "
        f"Point={max_pt_row['Point_Ratio']:.10f}, UB95={max_pt_row['Cond_UB95_Ratio']:.10f}"
    )
    print(
        f"Worst-case Cond 95% UB: omit {max_ub_row['Omitted_County']} ({max_ub_row['Hub_Market_Label']}): "
        f"k={max_ub_row['Pooled5_k']}, E={max_ub_row['Pooled5_E']:.12f}, "
        f"Point={max_ub_row['Point_Ratio']:.10f}, UB95={max_ub_row['Cond_UB95_Ratio']:.10f}"
    )

    prim_df["Breakeven_Mult_UB95_0_5"] = (prim_df["Poisson_Mean_UB95"] / 0.5) / prim_df["Pooled5_E"]
    prim_df["Pct_Cut_UB95_0_5"] = (1.0 - prim_df["Breakeven_Mult_UB95_0_5"]) * 100.0
    prim_df["Breakeven_Mult_Point_0_5"] = (prim_df["Pooled5_k"] / 0.5) / prim_df["Pooled5_E"]
    prim_df["Pct_Cut_Point_0_5"] = (1.0 - prim_df["Breakeven_Mult_Point_0_5"]) * 100.0
    print("\nDownward Benchmark-Scaling Break-Even Thresholds:")
    print(
        prim_df[[
            "Omitted_County", "Pooled5_k", "Pooled5_E",
            "Breakeven_Mult_UB95_0_5", "Pct_Cut_UB95_0_5",
            "Breakeven_Mult_Point_0_5", "Pct_Cut_Point_0_5",
        ]].to_string(index=False)
    )

    print("\n=== 3. TASK A: CSV2 GRANULARITY, FILTERING & CSV3 RECONCILIATION ===")
    print(f"CSV2 total rows: {len(df2)} | total nulls: {int(df2.isna().sum().sum())}")
    print(f"Unique SGO Report IDs: {df2['SGO Report ID'].nunique()} | Versions: {df2['SGO Report Version'].unique().tolist()}")
    print(f"Amendments: {df2['SGO Amendment'].unique().tolist()} | Road Types: {df2['Road Type'].value_counts().to_dict()}")

    recon_rows = []
    for (st, cty), grp in df2.groupby(["State", "County"]):
        c3_inj = int(
            df3[(df3["County Name"] == cty) & (df3["Benchmark Comparison"] == "Any-injury-reported (Observed, Dynamic)")]["Waymo Count"].iloc[0]
        )
        c3_air = int(
            df3[(df3["County Name"] == cty) & (df3["Benchmark Comparison"] == "Any Airbag Deployment")]["Waymo Count"].iloc[0]
        )
        in_tr = grp["Is NHTSA Reportable In-Transport"] == "True"
        surf = grp["Road Type"] == "Surface Street"
        fw = grp["Road Type"] == "Freeway"
        inj = grp["Is Any-Injury-Reported"] == "True"
        air = grp["Is Any Vehicle Airbag Deployment"] == "True"
        recon_rows.append({
            "State": st,
            "County": cty,
            "CSV2_Total": len(grp),
            "Excl_NotInTransport": int((~in_tr).sum()),
            "Excl_Freeway": int((in_tr & fw).sum()),
            "InTr_Surface": int((in_tr & surf).sum()),
            "CSV2_Inj_InTr_Surf": int((inj & in_tr & surf).sum()),
            "CSV3_Inj": c3_inj,
            "Inj_Match": int((inj & in_tr & surf).sum()) == c3_inj,
            "CSV2_Air_InTr_Surf": int((air & in_tr & surf).sum()),
            "CSV3_Air": c3_air,
            "Air_Match": int((air & in_tr & surf).sum()) == c3_air,
            "Min_YM": grp["Year Month"].min(),
            "Max_YM": grp["Year Month"].max(),
        })
    recon_df = pd.DataFrame(recon_rows)
    print("\nCounty-by-County CSV2 vs CSV3 Reconciliation:")
    print(recon_df.to_string(index=False))
    assert recon_df["Inj_Match"].all() and recon_df["Air_Match"].all()

    surf_intr_df = df2[(df2["Is NHTSA Reportable In-Transport"] == "True") & (df2["Road Type"] == "Surface Street")]
    ct = pd.crosstab([surf_intr_df["State"], surf_intr_df["County"]], surf_intr_df["Crash Type"])
    for col in OFFICIAL_CRASH_TYPES:
        if col not in ct.columns:
            ct[col] = 0
    ct = ct[OFFICIAL_CRASH_TYPES]
    ct["Total"] = ct.sum(axis=1)
    print("\nSurface-Street In-Transport (79 Rows) Across 11 Official Crash Types:")
    print(ct.to_string())

    print("\nIndependently Derived 5 Injury-Involved Evidence Records:")
    print(df2[df2["Is Any-Injury-Reported"] == "True"].to_string(index=False))

    print("\nIndependently Derived 3 Any-Vehicle Airbag Deployment Records:")
    print(df2[df2["Is Any Vehicle Airbag Deployment"] == "True"].to_string(index=False))

    print("\nExcluded Non-Surface or Not-In-Transport Records (4 Rows):")
    print(df2[(df2["Is NHTSA Reportable In-Transport"] != "True") | (df2["Road Type"] != "Surface Street")].to_string(index=False))

    print("\nHouston / Texas, Harris May 2026 (202605) Check:")
    print(df2[(df2["State"] == "Texas") & (df2["County"] == "Harris") & (df2["Year Month"] == "202605")].to_string(index=False))

    print("\nFlorida, Orange All Records Check:")
    print(df2[(df2["State"] == "Florida") & (df2["County"] == "Orange")].sort_values("Year Month").to_string(index=False))


if __name__ == "__main__":
    main()

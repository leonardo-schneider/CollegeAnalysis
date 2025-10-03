#%% 
import pandas as pd
df_institution = pd.read_csv("C:/Users/leona/Desktop/Masters/Data Mungin/FirstGroupProject/College_Scorecard_Raw_Data_05192025/Most-Recent-Cohorts-Institution.csv")
df_institution
df_field = pd.read_csv("C:/Users/leona/Desktop/Masters/Data Mungin/FirstGroupProject/College_Scorecard_Raw_Data_05192025/Most-Recent-Cohorts-Field-of-Study.csv")
df_field




#%%

df_institution_selected = df_institution[["HIGHDEG", "ST_FIPS", "REGION", "LOCALE", "CCBASIC", "CCSIZSET",
                                          "UGDS", "COSTT4_A", "DEP_STAT_PCT_IND", "COUNT_WNE_INC1_P10",
                                          "COUNT_WNE_INC2_P10", "COUNT_WNE_INC3_P10", "MD_EARN_WNE_P7", 
                                         "GRADS","CNTOVER150_3YR",
                                           "MDEARN_PD", "COUNT_NWNE_1YR", "COUNT_WNE_1YR","COUNT_NWNE_3YR", "COUNT_WNE_3YR",
                                          "COUNT_NWNE_5YR", "COUNT_WNE_5YR", "MD_EARN_WNE_1YR", "GT_THRESHOLD_1YR",  "GT_THRESHOLD_5YR",
                                          "MD_EARN_WNE_5YR"
                                          ]]
df_institution_selected
#%%

na_counts = df_institution_selected.isna().sum()
na_percentage = (na_counts / len(df_institution_selected)) * 100
total_rows_selected = len(df_institution_selected)



missing_report = pd.DataFrame({
    "Total" : total_rows_selected,
    "NA_count": na_counts,
    "NA_percentage":na_percentage

})
print(missing_report)
#%%

df_field_selected = df_field[["EARN_COUNT_MALE_WNE_1YR", "EARN_MALE_WNE_MDN_1YR", 
                              "EARN_COUNT_NOMALE_WNE_1YR", "EARN_NOMALE_WNE_MDN_1YR", 
                              "EARN_COUNT_NWNE_1YR", "EARN_COUNT_WNE_1YR",
                              "EARN_MDN_1YR", "EARN_GT_THRESHOLD_1YR",
                              "EARN_COUNT_HIGH_CRED_1YR", "EARN_IN_STATE_1YR", 
                              "EARN_COUNT_NWNE_HI_1YR", "EARN_COUNT_WNE_HI_1YR", 
                              "EARN_MDN_HI_1YR", "EARN_COUNT_NE_3YR",
                              "EARN_NE_MDN_3YR", "EARN_COUNT_WNE_3YR",
                              "EARN_CNTOVER150_3YR", "EARN_COUNT_MALE_NE_3YR",
                              "EARN_MALE_NE_MDN_3YR", "EARN_COUNT_NOMALE_NE_3YR",
                             "EARN_NOMALE_NE_MDN_3YR", "EARN_COUNT_NWNE_4YR", 
                             "EARN_COUNT_WNE_4YR", "EARN_MDN_4YR", 
                             "EARN_GT_THRESHOLD_4YR", "EARN_COUNT_MALE_WNE_4YR",
                            "EARN_MALE_WNE_MDN_4YR", "EARN_COUNT_NOMALE_WNE_4YR", 
                            "EARN_NOMALE_WNE_MDN_4YR", "EARN_COUNT_HIGH_CRED_4YR", 
                            "EARN_IN_STATE_4YR", "EARN_COUNT_NWNE_5YR", "EARN_COUNT_WNE_5YR",
                            "EARN_MDN_5YR", "EARN_GT_THRESHOLD_5YR", "EARN_COUNT_MALE_WNE_5YR",
                            "EARN_MALE_WNE_MDN_5YR", "EARN_COUNT_NOMALE_WNE_5YR",
                            "EARN_NOMALE_WNE_MDN_5YR", "EARN_COUNT_HIGH_CRED_5YR",
                            "EARN_IN_STATE_5YR", "EARN_COUNT_NWNE_HI_2YR", "EARN_COUNT_WNE_HI_2YR",
                              "EARN_MDN_HI_2YR", "EARN_CNTOVER150_HI_2YR"

]]


mask = ((df_field_selected) == "") | (df_field_selected == "PS") | (df_field_selected.isna())
na_or_ps = mask.sum()
na_or_ps_percentage = (na_or_ps / len(df_field_selected)) * 100
valid_count = (~mask).sum()
total_rows = len(df_field_selected)


missing_report = pd.DataFrame({
    "Total" : total_rows,
    "Missing_or_PS_count": na_or_ps,
    "Missing_or_PS_percent": na_or_ps_percentage,
    "Valid_count": valid_count
})

missing_over_50 = missing_report[missing_report["Missing_or_PS_percent"] < 50]


# print(missing_over_50)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
pd.set_option("display.max_rows", None)

print(missing_report)
#%%

numeric_only = pd.to_numeric(df_field_selected['EARN_COUNT_WNE_1YR'], errors="coerce").dropna()
numeric_only.describe()

#%%


df_num = df_field_selected.apply(pd.to_numeric, errors="coerce")


summary = df_num.describe().T


total_rows = len(df_num)
summary["Total"] = total_rows
summary["Missing_count"] = df_num.isna().sum()
summary["Missing_percent"] = (summary["Missing_count"] / total_rows) * 100
summary["Valid_count"] = total_rows - summary["Missing_count"]


summary.to_excel("summary_numeric.xlsx")

print("Resumo salvo em summary_numeric.xlsx")
print(summary.head())

#%%

df_cat = df_institution_selected.copy()


categorical_cols = ["HIGHDEG", "ST_FIPS", "REGION", "LOCALE", "CCBASIC", "CCSIZSET"]
df_cat[categorical_cols] = df_cat[categorical_cols].astype("category")

categorical_summary = df_cat[categorical_cols].describe().T
print(categorical_summary)

#%%

#Categorical variables
#"UNITID", "INSTNM", "CONTROL", "HIGHDEG", "ST_FIPS", "REGION", "LOCALE", "CCBASIC", "CCSIZSET", "UGDS",
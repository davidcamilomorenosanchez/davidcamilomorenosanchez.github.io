import pandas as pd, numpy as np
d=pd.read_csv('data/raw.csv',encoding='utf-8-sig',low_memory=False)
def s(x): return x.astype(str).str.strip()
out=pd.DataFrame()
out['id']=range(1,len(d)+1)
out['use_case']=d['2_use_case_name'].astype(str).str.strip().str.replace(r'\s+',' ',regex=True)
out['agency_abbr']=d['3_abr'].astype(str).str.strip()
out['agency']=d['3_agency'].astype(str).str.strip().replace({'United States Agency for International Development':'U.S. Agency for International Development'})
t=d['8_topic_area'].fillna('').astype(str).str.strip()
def topic(x):
    x=x.lower()
    if x.startswith('mission-enab') or 'mission-enab' in x: return 'Mission-Enabling'
    if x.startswith('health'): return 'Health & Medical'
    if x.startswith('government services'): return 'Government Services'
    if x.startswith('diplomacy'): return 'Diplomacy & Trade'
    if x.startswith('law'): return 'Law & Justice'
    if x.startswith('science'): return 'Science & Space'
    if x.startswith('energy'): return 'Energy & Environment'
    if x.startswith('education'): return 'Education & Workforce'
    if x.startswith('emergency'): return 'Emergency Management'
    if x.startswith('transport'): return 'Transportation'
    return 'Other / Unspecified'
out['topic']=t.map(topic)
st=d['16_dev_stage'].fillna('').astype(str).str.strip()
m={'Initiated':'1 Planning','Planned':'1 Planning','Acquisition and/or Development':'2 Development','Implementation and Assessment':'3 Implementation','Operation and Maintenance':'4 Operation','In production':'4 Operation','In mission':'4 Operation','Retired':'5 Retired'}
out['stage']=st.map(m).fillna('Unknown')
im=d['17_impact_type'].fillna('').astype(str).str.strip().str.lower()
out['impact']=np.select([im=='both',im.str.startswith('rights'),im.str.startswith('safety'),im=='neither'],['Rights & Safety','Rights-impacting','Safety-impacting','Neither'],'Unknown')
dm=d['22_dev_method'].fillna('').astype(str).str.lower()
out['sourcing']=np.select([dm.str.contains('both'),dm.str.contains('contracting'),dm.str.contains('in-house')],['Mixed','Contracted','In-house'],'Unknown')
out['custom_code']=d['37_custom_code'].fillna('').astype(str).str.strip().replace({'':'Unknown','nan':'Unknown'})
out['has_pii']=d['29_contains_pii'].fillna('').astype(str).str.strip().replace({'':'Unknown'})
di=pd.to_datetime(d['18_date_initiated'],errors='coerce'); dp=pd.to_datetime(d['20_date_implemented'],errors='coerce')
di=di.where((di.dt.year>=2010)&(di.dt.year<=2025)); dp=dp.where((dp.dt.year>=2010)&(dp.dt.year<=2025))
out['date_initiated']=di.dt.strftime('%Y-%m-%d'); out['date_implemented']=dp.dt.strftime('%Y-%m-%d')
out['year_initiated']=di.dt.year; out['year_implemented']=dp.dt.year
lt=((dp-di).dt.days/30.44).round(1); out['lead_time_months']=lt.where(lt>=0)
out=out[out['use_case'].str.lower()!='nan']
out.to_csv('data/ai_projects.csv',index=False,encoding='utf-8-sig')
n=len(out); print('rows',n)
print(out['stage'].value_counts().sort_index().to_dict())
print('operation %',round((out.stage=='4 Operation').mean()*100,1),' retired %',round((out.stage=='5 Retired').mean()*100,1))
print('impact',out['impact'].value_counts().to_dict())
print('sourcing',out['sourcing'].value_counts().to_dict())
print('lead time n',out.lead_time_months.notna().sum(),'median',out.lead_time_months.median(),'mean',round(out.lead_time_months.mean(),1))
print(out['topic'].value_counts().to_dict())
print(out.year_initiated.value_counts().sort_index().to_dict())

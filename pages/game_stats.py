import pandas as pd
import streamlit as st
import numpy as np
import plotly.graph_objects as go

#Page title 
st.title("Game Statistics and Map")

#Read in dataset 
df = pd.read_csv(r'C:\Users\E_A_H\OneDrive\Desktop\data science projects\TSUbasketball\TSUdata.csv')
#filter dataset to get only needed columns
df_stats=df[['Date', "Opponent",'Game_Latitude','Game_Longitude', "TSUscore", "Oppscore", "TSU_AST", "Opp_AST", 
            "TSU_RB", "Opp_RB", "TSU_BLK", "Opp_BLK", "TSU_STL", "Opp_STL", "TSU_FG_PCT", "Opp_FG_PCT",
            "TSU_FG3_PCT", "Opp_FG3_PCT", "TSU_FT_PCT","Opp_FT_PCT"]]
#rename coordinate columns so that streamlit can recognize them & columns can be used in map
df_stats=df_stats.rename(columns={"Game_Latitude":"lat", "Game_Longitude": "lon", 
                                "TSUscore": "TSU_score", "Oppscore": "Opp_score"})

#Add the selection box (dropdown menu)
selected_date = st.selectbox(
    "Choose a game date to display game statistics & map:", df_stats["Date"])

#Create filtered data based on dropdown
selected_row=df_stats[df_stats['Date'] == selected_date]

#generate game statistics table
Labels_list=['Game Points', 'Assists', 'Rebounds', 'Blocks', 'Steals', 'Field Goal %', '3-point %', 'Free Throw %']
selected_row['TSU_FG_PCT']=np.round(selected_row['TSU_FG_PCT']*100,1)
selected_row['Opp_FG_PCT']=np.round(selected_row['Opp_FG_PCT']*100,1)
selected_row['TSU_FG3_PCT']=np.round(selected_row['TSU_FG3_PCT']*100,1)
selected_row['Opp_FG3_PCT']=np.round(selected_row['Opp_FG3_PCT']*100,1)
selected_row['TSU_FT_PCT']=np.round(selected_row['TSU_FT_PCT']*100,1)
selected_row['Opp_FT_PCT']=np.round(selected_row['Opp_FT_PCT']*100,1)
#create list for TSU stats, will begin with college name as the Team
TSU_list=["Tennessee State University"]
# making empty Opp_list for Opponent stats instead of one with the word Opponent 
Opp_list=[]
for col in selected_row.columns:
    if 'TSU_' in col:
        TSU_list.extend(selected_row[col]) 
    elif 'Opponent' in col:
        Opp_list.extend(selected_row[col])
    elif 'Opp_' in col:
        Opp_list.extend(selected_row[col])
    else:
        continue

#create statsitics table
fig = go.Figure(data=[go.Table(
  header=dict(
    values=['Statistic','Tennessee State University', Opp_list[0]],
    line_color='darkslategray',
    fill_color='royalblue',
    align=['left'],
    font=dict(color='white', size=14),height=40
  ),
  cells=dict(
    values=[
      Labels_list,
      [TSU_list[1], TSU_list[2], TSU_list[3], TSU_list[4], TSU_list[5], TSU_list[6], TSU_list[7], TSU_list[8]],
      [Opp_list[1], Opp_list[2], Opp_list[3], Opp_list[4], Opp_list[5], Opp_list[6], Opp_list[7], Opp_list[8]]],
    line_color='darkslategray',
    fill_color = ['white'],
    align = ['left'],
    font = dict(color = 'darkslategray', size = 14)
    ))
])
fig.update_traces(columnwidth=[0.5, 1, 1], selector=dict(type="table")).update_layout(margin=dict(l=10, r=10, t=10, b=10))

# Group statistics table and map inside a container
with st.container(border=True):
  col1, col2 = st.columns([0.7, 0.3])

  with col1:
    st.text("Game Statistics")
    st.plotly_chart(fig, width='stretch')

  with col2:
    st.text("Map of Game Location")
    st.map(selected_row, latitude="lat", longitude="lon", width='stretch')
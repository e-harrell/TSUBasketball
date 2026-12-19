import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
import plotly.express as px

#set page title and width
st.set_page_config(page_title="Team Statistics", layout="wide")
st.title("Team Statistics")

#read in data
df = pd.read_csv(r'C:\Users\E_A_H\OneDrive\Desktop\data science projects\TSUbasketball\TSUdata.csv')

#create  sidebar radio button selector
chart_choice = st.sidebar.radio(
    "Choose a statistic to display:",["Game Points", "Assists", "Rebounds", "Blocks","Steals","Field Goal Percentage", "3-Point Percentage", "Free Throw Percentage"])

#create charts
if chart_choice == "Game Points":
    st.subheader("Game Points")
    TSUpoints=df[['Date', 'TSUscore']]
    TSUpoints['Team'] = 'TSU'
    TSUpoints=TSUpoints.rename(columns={'TSUscore': 'Game Points'})
    OPPpoints=df[['Date', 'Oppscore']]
    OPPpoints['Team'] = 'Opponent'
    OPPpoints=OPPpoints.rename(columns={'Oppscore': 'Game Points'})
    Points=pd.concat([TSUpoints,OPPpoints],ignore_index=True)
    fig = px.line(
    Points,
    x="Date",
    y="Game Points",
    color="Team",
    markers=True, color_discrete_map={
        "Opponent": "crimson",     
        "TSU": "#171796"      
        }
        )
    fig.update_traces(textposition="top center").update_xaxes(tickangle=45,ticklabelstep=2)
    st.plotly_chart(fig, width='stretch')    
    st.text(f"During the 2025-26 season, the TSU men's basketball team scored an average of {int(np.mean(df['TSUscore']))} points per game while their opponent scored an average of {int(np.mean(df['Oppscore']))} points per game. The highest score for TSU was {max(df['TSUscore'])} points which occurred on {df.loc[df['TSUscore'].idxmax(), 'Date']} against {df.loc[df['TSUscore'].idxmax(), 'Opponent']}. The highest score by an opponent was {max(df['Oppscore'])} points which occurred on {df.loc[df['Oppscore'].idxmax(), 'Date']} by {df.loc[df['Oppscore'].idxmax(), 'Opponent']}. TSU's lowest score was {min(df['TSUscore'])} points on {df.loc[df['TSUscore'].idxmin(), 'Date']} against {df.loc[df['TSUscore'].idxmin(), 'Opponent']}. The lowest score of TSU opponents was {min(df['Oppscore'])} points on {df.loc[df['Oppscore'].idxmin(), 'Date']} by {df.loc[df['Oppscore'].idxmin(), 'Opponent']}.")
elif chart_choice == "Assists":
    st.subheader("Assists")
    TSUAST=df[['Date', 'TSU_AST']]
    TSUAST['Team'] = 'TSU'
    TSUAST=TSUAST.rename(columns={'TSU_AST': 'Assists'})
    OPPAST=df[['Date', 'Opp_AST']]
    OPPAST['Team'] = 'Opponent'
    OPPAST=OPPAST.rename(columns={'Opp_AST': 'Assists'})
    Assists=pd.concat([TSUAST,OPPAST],ignore_index=True)
    fig = px.bar(
    Assists,
    x="Date",
    y="Assists",
    color="Team",
    barmode="group", color_discrete_map={
        "Opponent": "crimson",     
        "TSU": "#171796"      
        }
    )
    st.plotly_chart(fig, width='stretch')
    st.text(f"During the 2025-26 season, the TSU men's basketball team had an average of {int(np.mean(df['TSU_AST']))} assists per game while their opponent had an average of {int(np.mean(df['Opp_AST']))} assists per game. The highest number of TSU assists was on {df.loc[df['TSU_AST'].idxmax(), 'Date']} when {max(df['TSU_AST'])} assists were made against {df.loc[df['TSU_AST'].idxmax(), 'Opponent']}. The highest number of assists by an opponent was {max(df['Opp_AST'])} assists made on {df.loc[df['Opp_AST'].idxmax(), 'Date']} by {df.loc[df['Opp_AST'].idxmax(), 'Opponent']}. TSU's lowest number of assists in a game was {min(df['TSU_AST'])} assists on {df.loc[df['TSU_AST'].idxmin(), 'Date']} against {df.loc[df['TSU_AST'].idxmin(), 'Opponent']}. The lowest number of assists by TSU opponents was {min(df['Opp_AST'])} assists on {df.loc[df['Opp_AST'].idxmin(), 'Date']} by {df.loc[df['Opp_AST'].idxmin(), 'Opponent']}.")
elif chart_choice == "Rebounds":
    st.subheader("Rebounds")
    TSURB=df[['Date', 'TSU_RB']]
    TSURB['Team'] = 'TSU'
    TSURB=TSURB.rename(columns={'TSU_RB': 'Rebounds'})
    OPPRB=df[['Date', 'Opp_RB']]
    OPPRB['Team'] = 'Opponent'
    OPPRB=OPPRB.rename(columns={'Opp_RB': 'Rebounds'})
    Rebounds=pd.concat([TSURB,OPPRB],ignore_index=True)
    fig = px.bar(Rebounds, x="Date", y="Rebounds", color="Team", barmode="group", color_discrete_map={
        "Opponent": "crimson",     
        "TSU": "#171796"      
        })
    st.plotly_chart(fig, width='stretch')
    st.text(f"The TSU men's basketball team recovered an average of {int(np.mean(df['TSU_RB']))} rebounds per game during the 2025-26 season while their opponent recovered an average of {int(np.mean(df['Opp_RB']))} rebounds per game. The highest number of rebounds recovered by TSU in a single game was {max(df['TSU_RB'])} which occurred on {df.loc[df['TSU_RB'].idxmax(), 'Date']} against {df.loc[df['TSU_RB'].idxmax(), 'Opponent']}. The highest number of rebounds recovered by an opponent during a game was {max(df['Opp_RB'])} rebounds which occurred on {df.loc[df['Opp_RB'].idxmax(), 'Date']} by {df.loc[df['Opp_RB'].idxmax(), 'Opponent']}. TSU's lowest number of rebounds was {min(df['TSU_RB'])} rebounds recovered on {df.loc[df['TSU_RB'].idxmin(), 'Date']} against {df.loc[df['TSU_RB'].idxmin(), 'Opponent']}. The lowest number of rebounds recovered by TSU opponents in a game was {min(df['Opp_RB'])} rebounds on {df.loc[df['Opp_RB'].idxmin(), 'Date']} by {df.loc[df['Opp_RB'].idxmin(), 'Opponent']}.")
elif chart_choice== "Blocks":
    st.subheader("Blocks") 
    TSUblocks=df[['Date', 'TSU_BLK']]
    TSUblocks['Team'] = 'TSU'
    TSUblocks=TSUblocks.rename(columns={'TSU_BLK': 'Blocks'})
    OPPblocks=df[['Date', 'Opp_BLK']]
    OPPblocks['Team'] = 'Opponent'
    OPPblocks=OPPblocks.rename(columns={'Opp_BLK': 'Blocks'})
    Blocks=pd.concat([TSUblocks,OPPblocks],ignore_index=True)
    fig = px.line(
    Blocks,
    x="Date",
    y="Blocks",
    color="Team",
    markers=True, color_discrete_map={
        "Opponent": "crimson",     
        "TSU": "#171796"      
        }
        )
    fig.update_traces(textposition="top center").update_xaxes(tickangle=45,ticklabelstep=2)
    st.plotly_chart(fig, width='stretch')
    st.text(f"The TSU mean's basketball team had an average of {int(np.mean(df['TSU_BLK']))} blocks per game during the 2025-26 season compared to {int(np.mean(df['Opp_BLK']))} blocks per game for their opponents. The game with the highest number of blocks for TSU came on {df.loc[df['TSU_BLK'].idxmax(), 'Date']} when TSU had {max(df['TSU_BLK'])} blocks against {df.loc[df['TSU_BLK'].idxmax(), 'Opponent']}. The highest number of opponent blocks came on {df.loc[df['Opp_BLK'].idxmax(), 'Date']} when {df.loc[df['Opp_BLK'].idxmax(), 'Opponent']} had {max(df['Opp_BLK'])} blocks. The lowest number of TSU blocks occurred on {df.loc[df['TSU_BLK'].idxmin(), 'Date']} when they had {min(df['TSU_BLK'])} blocks against {df.loc[df['TSU_BLK'].idxmin(), 'Opponent']}. The lowest number of blocks committed by a TSU opponent was on {df.loc[df['Opp_BLK'].idxmin(), 'Date']} when {df.loc[df['Opp_BLK'].idxmin(), 'Opponent']} had {min(df['Opp_BLK'])} blocks.")
elif chart_choice == "Steals":
    st.subheader("Steals")
    df['TSU steals'] = df['TSU_STL']
    df['Opponent steals']=df['Opp_STL']
    columns_to_plot = ["TSU steals", "Opponent steals"]
    custom_colors = ["#171796", "#DC143C"]
    chart = (
        alt.Chart(df)
        .transform_fold(
            columns_to_plot,
            as_=["Metric", "Value"]
        )
        .mark_line(point=True)
        .encode(
            x=alt.X("Date:T", title="Date of Game"),
            y=alt.Y("Value:Q", title="Steals"),
            color=alt.Color(
                "Metric:N",
                scale=alt.Scale(domain=columns_to_plot, range=custom_colors),
                legend=alt.Legend(title="Steals")
            ),
            tooltip=[alt.Tooltip("Date:T", title="Date", format="%b %d, %Y"),
                alt.Tooltip("Metric:N", title="Category"),
                alt.Tooltip("Value:Q", title="Steals")]))
    st.altair_chart(chart, width='stretch')
    st.text(f"During the 2025-26 season, the TSU men's basketball team had an average of {int(np.mean(df['TSU steals']))} steals per game while their opponent scored an average of {int(np.mean(df['Opponent steals']))} steals per game. The highest number of steals for TSU was {max(df['TSU steals'])} steals which occurred on {df.loc[df['TSU steals'].idxmax(), 'Date']} against {df.loc[df['TSU steals'].idxmax(), 'Opponent']}. The highest number of steals by an opponent was {max(df['Opponent steals'])} steals which occurred on {df.loc[df['Opponent steals'].idxmax(), 'Date']} by {df.loc[df['Opponent steals'].idxmax(), 'Opponent']}. TSU's lowest number of steals was {min(df['TSU steals'])} steals on {df.loc[df['TSU steals'].idxmin(), 'Date']} against {df.loc[df['TSU steals'].idxmin(), 'Opponent']}. The lowest number of steals by TSU opponents was {min(df['Opponent steals'])} steals on {df.loc[df['Opponent steals'].idxmin(), 'Date']} by {df.loc[df['Opponent steals'].idxmin(), 'Opponent']}.")
elif chart_choice == "Field Goal Percentage":
    st.subheader("Field Goal (FG) Percentage")
    df['TSU FG %']=df['TSU_FG_PCT']*100
    df['Opponent FG %']=df['Opp_FG_PCT']*100
    columns_to_plot = ["TSU FG %", "Opponent FG %"]
    custom_colors = ["#171796", "#DC143C"]
    chart = (
        alt.Chart(df)
        .transform_fold(
            columns_to_plot,
            as_=["Metric", "Value"]
        )
        .mark_line(point=True)
        .encode(
            x=alt.X("Date:T", title="Date of Game",),
            y=alt.Y("Value:Q", title="Field Goals Percentage"),
            color=alt.Color(
                "Metric:N",
                scale=alt.Scale(domain=columns_to_plot, range=custom_colors),
                legend=alt.Legend(title="Category")
            ),
            tooltip=[alt.Tooltip("Date:T", title="Date", format="%b %d, %Y"),
                alt.Tooltip("Metric:N", title="Category"),
               alt.Tooltip("Value:Q", title="Value")]))
    st.altair_chart(chart, width='stretch')
    st.write(f"The average field goal percentage for the TSU basketball team during the 2025-26 season was {np.round(np.mean(df['TSU FG %']),1)}% for each game compared to  {np.round(np.mean(df['Opponent FG %']),1)}% for their opponents. TSU's highest field goal percentage came on {df.loc[df['TSU FG %'].idxmax(), 'Date']} when {max(df['TSU FG %'])}% of field goals were made against {df.loc[df['TSU FG %'].idxmax(), 'Opponent']}. TSU's lowest field goal percentage came on {df.loc[df['TSU FG %'].idxmin(), 'Date']} when {min(df['TSU FG %'])}% of field goals were made against {df.loc[df['TSU FG %'].idxmin(), 'Opponent']}. The highest field goal percentage for TSU Opponents was {max(df['Opponent FG %'])}% by {df.loc[df['Opponent FG %'].idxmax(), 'Opponent']} on {df.loc[df['Opponent FG %'].idxmax(), 'Date']}. The lowest field goal percentage by TSU opponents was {min(df["Opponent FG %"])}% by {df.loc[df['Opponent FG %'].idxmin(), "Opponent"]} and occurred on {df.loc[df['Opponent FG %'].idxmin(), 'Date']}.")
elif chart_choice == "3-Point Percentage":
    st.subheader("3-Point Percentage")
    df['TSU 3-Point %']=df['TSU_FG3_PCT']*100
    df['Opponent 3-Point %']=df['Opp_FG3_PCT']*100
    columns_to_plot = ["TSU 3-Point %", "Opponent 3-Point %"]
    custom_colors = ["#171796", "#DC143C"]
    chart = (
        alt.Chart(df)
        .transform_fold(
            columns_to_plot,
            as_=["Metric", "Value"]
        )
        .mark_line(point=True)
        .encode(
            x=alt.X("Date:T", title="Date of Game"),
            y=alt.Y("Value:Q", title="3-Point Percentage"),
            color=alt.Color(
                "Metric:N",
                scale=alt.Scale(domain=columns_to_plot, range=custom_colors),
                legend=alt.Legend(title="Category")
            ),
            tooltip=[alt.Tooltip("Date:T", title="Date", format="%b %d, %Y"),
                alt.Tooltip("Metric:N", title="Category"),
               alt.Tooltip("Value:Q", title="Value")]))
    st.altair_chart(chart, width='stretch')
    st.write(f"The average 3-point percentage for the TSU basketball team was {np.round(np.mean(df['TSU 3-Point %']),1)}% for each game during the 2025-26 season compared to {np.round(np.mean(df['Opponent 3-Point %']),1)}% for their opponents. TSU's highest 3-point percentage came on {df.loc[df['TSU 3-Point %'].idxmax(), 'Date']} when {max(df['TSU 3-Point %'])}% of 3 pointers were made against {df.loc[df['TSU 3-Point %'].idxmax(), 'Opponent']}. Their lowest 3-point percentage came on {df.loc[df['TSU 3-Point %'].idxmin(), 'Date']} when {min(df['TSU 3-Point %'])}% of 3-pointers were made against {df.loc[df['TSU 3-Point %'].idxmin(), 'Opponent']}. The opponent with the highest 3-pointer percentage was {df.loc[df["Opponent 3-Point %"].idxmax(), "Opponent"]} who made {max(df["Opponent 3-Point %"])}% of their 3-pointers on {df.loc[df["Opponent 3-Point %"].idxmax(), "Date"]}. The lowest 3-pointer percentage was on {df.loc[df["Opponent 3-Point %"].idxmin(), 'Date']} when {df.loc[df["Opponent 3-Point %"].idxmin(), 'Opponent']} made {min(df["Opponent 3-Point %"])}% of their 3-pointers.")
elif chart_choice == "Free Throw Percentage":
    st.subheader("Free Throw Percentage")
    df['TSU Free Throw %']=df['TSU_FT_PCT']*100
    df['Opponent Free Throw %']=df['Opp_FT_PCT']*100
    columns_to_plot = ["TSU Free Throw %", "Opponent Free Throw %"]
    custom_colors = ["#171796", "#DC143C"]
    chart = (
        alt.Chart(df)
        .transform_fold(
            columns_to_plot,
            as_=["Metric", "Value"]
        )
        .mark_line(point=True)
        .encode(
            x=alt.X("Date:T", title="Date of Game"),
            y=alt.Y("Value:Q", title="Free Throw Percentage"),
            color=alt.Color(
                "Metric:N",
                scale=alt.Scale(domain=columns_to_plot, range=custom_colors),
                legend=alt.Legend(title="Category")
            ),
            tooltip=[alt.Tooltip("Date:T", title="Date", format="%b %d, %Y"),
                alt.Tooltip("Metric:N", title="Category"),
               alt.Tooltip("Value:Q", title="Value")]))
    st.altair_chart(chart, width='stretch')
    st.write(f"During the 2025-26 season, the average free throw percentage for the TSU basketball team was {np.round(np.mean(df['TSU Free Throw %']),1)}% for each game compared to {np.round(np.mean(df['Opponent Free Throw %']),1)}% for their opponents. TSU's highest free throw percentage came on {df.loc[df['TSU Free Throw %'].idxmax(), 'Date']} when {np.round(max(df['TSU Free Throw %']),1)}% of free throws were made against {df.loc[df['TSU Free Throw %'].idxmax(), 'Opponent']}. TSU's lowest free throw percentage came on {df.loc[df['TSU Free Throw %'].idxmin(), 'Date']} when {min(df['TSU Free Throw %'])}% of free throws were made against {df.loc[df['TSU Free Throw %'].idxmin(), 'Opponent']}. The highest free throw percentage for TSU opponents was {max(df["Opponent Free Throw %"])}% by {df.loc[df["Opponent Free Throw %"].idxmax(), "Opponent"]} on {df.loc[df["Opponent Free Throw %"].idxmax(), "Date"]}. The lowest free throw percentage by a TSU opponent came on {df.loc[df["Opponent Free Throw %"].idxmin(), 'Date']} where {df.loc[df["Opponent Free Throw %"].idxmin(),"Opponent"]} completed {min(df["Opponent Free Throw %"])}% of their free throws.")
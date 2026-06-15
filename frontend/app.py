import streamlit as st
from add_update_ui import add_update_tab
from analytics_ui import analytics_tab


st.title("Expense Management System")

tab1, tab2=st.tabs(["Add/Update", "Analytics"])

with tab1:
    add_update_tab()
with tab2:
    analytics_tab()













































































# import streamlit as st
# import pandas as pd
# expense_dt=st.date_input("Expense_Date:")
# if expense_dt:
#     st.write(f"Fetching expenses for {expense_dt}")

# #Text elements
# st.header("Streamlit Core Features")
# st.subheader("Text Elements")
# st.text("This is a simple text element.")

# #Data display
# st.subheader("Data Display")
# st.write("Here is as simple table")

# df=pd.DataFrame({
#     "Date": ["2024-08-01", "2024-08-02", "2024-08-03"],
#     "Amount":[250, 134, 340]
# })
# st.table(df)

# #Charts
# st.subheader("Charts")
# st.line_chart([1, 2, 3, 4])


# #User input
# st.subheader("User Input")
# Value=st.slider("Select a value", 0, 100)
# st.write(f"Selected value:{Value}")

# st.title("Interactive Widgets Example")

# #Checkbox
# if st.checkbox("Show/Hide"):
#     st.write("Checkbox is checked!")

# #Selectbox
# option=st.selectbox("Category", ["Rent", "Food"], label_visibility= "collapsed")
# st.write(f"You selcted:{option}")


# #Multiselct
# options=st.multiselect("Selct multiple numbers", [1,2,3,4])
# st.write(f"You selected:{options}")






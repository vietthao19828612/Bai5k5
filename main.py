import streamlit as st, pandas as pd
data = pd.DataFrame({'Ten':['Trung','Hoang'],
      'Toan':[3,6],
      'Van':[8,5]
})
data_copy= data.copy()
st.write('DL ban dau')
st.dataframe(data)
st.write('DL copy')
st.dataframe(data_copy)
new_data = {'Ten':'Trang','Toan':8,'Van':9}
data_copy = data_copy._append(new_data, ignore_index=True)
st.write('DL them hang')
st.dataframe(data_copy)
#df = pd.DataFrame({'A':[1,2],'C':[3,4]})
#new_df = pd.DataFrame({'B':[5]})
#df = df._append(new_df,sort=False)
#st.dataframe(df)
data_copy.insert(loc = 3 , column='Anh', value=[7,8,9])
st.write('DL them cot')
st.dataframe(data_copy)
dt2 = pd.DataFrame({'c1':[10,11],
                   'c2':[12,13]})
st.write('DL ban dau')
st.dataframe(dt2)
st.write('tang/giam cung 1 series')
st.dataframe(dt2.add([10,50]))
st.dataframe(dt2.sub([10,90]))
st.write('SX giam diem toan')
st.dataframe(data_copy.nlargest(3,'Toan','all'))
st.dataframe(data_copy.nsmallest(3,'Van','all'))

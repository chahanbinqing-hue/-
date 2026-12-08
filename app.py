# -*- coding: utf-8 -*-
# -*- coding: utf-8 -*-

import streamlit as st
import numpy as np
import pandas as pd

st.title("Web App")
st.write("**中午去吃汉堡王**")

answer = st.button('好的')

if answer == True:
     st.write('还要吃冰淇淋')
else:
     st.write('Goodbye')
    
data = {
    'lat': np.random.randn(100) / 100 + 35.68,
    'lon': np.random.randn(100) / 100 + 139.75,
}
map_data = pd.DataFrame(data)
# 地図に散布図を描く
st.map(map_data)
from PIL import Image
image = Image.open('dog1.jpg')
st.image(image,width=400)
